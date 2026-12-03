"""evaluate.py --mlflow: one MLflow run, one trace per case, the computed verdicts attached as assessments.
Runs against a local SQLite tracking store with the scripted fake client (no network, no key, no Databricks)."""
from __future__ import annotations

import json
import sys

import pytest

mlflow = pytest.importorskip("mlflow")

import civiclens_api.evaluate as ev  # noqa: E402
import civiclens_api.investigator as inv  # noqa: E402
from civiclens_api.investigator import Scope  # noqa: E402
from test_investigator import FakeClient  # noqa: E402

FINAL = ("final_answer", {"facts": [], "interpretation": "The snapshot does not contain that.", "citations": [],
                          "insufficient_evidence": True})


def _run(tmp_path, monkeypatch, snapshot_path, argv_extra=()):
    cases = [{"id": "T1", "cat": "no_evidence", "q": "How many employees does the top vendor have?", "scope": Scope("036", 2025),
              "ref": lambda s, sc: [], "expect_insufficient": True},
             {"id": "T2", "cat": "factual", "q": "Who received the most?", "scope": Scope("036", 2025), "ref": lambda s, sc: []}]
    turns = [[("aggregate_spend", {"group_by": "recipient", "limit": 5})], [FINAL],      # T1: one tool call, then the answer
             [FINAL]]                                                                     # T2: answers directly
    monkeypatch.setattr(ev, "CASES", cases)
    monkeypatch.setattr(inv, "_client", lambda: FakeClient(turns))
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-not-a-key")
    monkeypatch.setenv("CIVICLENS_SNAPSHOT", str(snapshot_path))
    monkeypatch.setenv("MLFLOW_TRACKING_URI", f"sqlite:///{tmp_path / 'mlflow.db'}")
    monkeypatch.setenv("CIVICLENS_MLFLOW_EXPERIMENT", "civiclens-test")
    monkeypatch.setenv("MLFLOW_DISABLE_AGENT_HINT", "1")
    mlflow.set_tracking_uri(f"sqlite:///{tmp_path / 'mlflow.db'}")
    monkeypatch.chdir(tmp_path)                           # the local store writes artifacts under ./mlruns
    out = tmp_path / "eval"
    monkeypatch.setattr(sys, "argv", ["evaluate", "--out", str(out), "--no-judge", *argv_extra])
    before = (inv.run_tool, inv.verify)
    assert ev.main() == 0
    assert (inv.run_tool, inv.verify) == before          # the tracing wrappers are removed when the run ends
    return out


def test_mlflow_run_has_metrics_artifacts_and_one_trace_per_case(tmp_path, monkeypatch, snapshot_path):
    out = _run(tmp_path, monkeypatch, snapshot_path, ["--mlflow"])
    record = json.loads((out / "mlflow.json").read_text())
    assert record["traces_logged"] == 2 and record["cases"] == 2 and record["tracking"] == "local"
    assert "host" not in json.dumps(record).lower() and "token" not in json.dumps(record).lower()

    run = mlflow.get_run(record["run_id"])
    results = json.loads((out / "results.json").read_text())
    assert run.data.metrics["verified_passed"] == results["summary"]["verified_passed"]      # MLflow records, it does not re-score
    assert run.data.metrics["verified_pass_rate"] == results["summary"]["verified_passed"] / 2
    assert run.data.params["set"] == "regression" and run.data.tags["eval_set"] == "regression"
    artifacts = {a.path for a in mlflow.MlflowClient().list_artifacts(record["run_id"])}
    assert {"results.json", "results.md", "cases.json"} <= artifacts

    traces = mlflow.search_traces(locations=[record["experiment_id"]], return_type="list", include_spans=True)
    by_case = {t.data.spans[0].inputs["case_id"]: t for t in traces}
    assert set(by_case) == {"T1", "T2"}
    names = [s.name for s in by_case["T1"].data.spans]
    assert names[0] == "case T1" and "run_tool" in names and "verify" in names
    assert "run_tool" not in [s.name for s in by_case["T2"].data.spans]                      # T2 called no tool
    root = by_case["T1"].data.spans[0]
    assert root.inputs["question"].startswith("How many employees") and root.outputs["verified_pass"] is True
    tool = next(s for s in by_case["T1"].data.spans if s.name == "run_tool")
    assert tool.inputs["name"] == "aggregate_spend" and tool.outputs                         # arguments in, rows out
    feedback = {a.name: a.value for a in by_case["T1"].info.assessments}
    assert feedback["verified_pass"] is True and feedback["citations_valid"] is True and "judge_pass" in feedback


def test_without_the_flag_nothing_touches_mlflow(tmp_path, monkeypatch, snapshot_path):
    out = _run(tmp_path, monkeypatch, snapshot_path)
    assert (out / "results.json").exists() and not (out / "mlflow.json").exists()
    assert not (tmp_path / "mlflow.db").exists()


def test_the_public_api_never_imports_mlflow():
    import civiclens_api.main as main_module
    source = open(main_module.__file__).read() + open(inv.__file__).read()
    assert "mlflow" not in source
