"""Optional MLflow logging for the investigator evaluation (never used by the public API).

    python -m civiclens_api.evaluate --set regression --mlflow

With --mlflow, one evaluation run becomes one MLflow run in an experiment, and every case becomes one trace:

    case C1 (root span: the question, its scope, and the verdict)
      |- claude messages.create      one span per model turn (mlflow.anthropic autologging: prompt, tool calls, tokens)
      |- run_tool                    one span per SQL tool the model called (arguments in, rows out)
      |- verify                      the server-side check of every fact against the tool rows
      |- judge                       the second model's unsupported-claim review (also an autologged model call)

The verdicts the evaluation already computes are attached to each trace as assessments (verified_pass, numeric_correct,
citations_valid from code; judge_pass from the LLM judge), and the run carries the summary as params and metrics plus
results.json / results.md and a per-case table. Nothing is scored differently: MLflow records what evaluate.py computed.

Where it logs is decided by the standard MLflow environment (MLFLOW_TRACKING_URI, e.g. "databricks", or a local path):
  CIVICLENS_MLFLOW_EXPERIMENT   experiment name (Databricks needs an absolute workspace path, e.g. /Shared/civiclens-investigator-eval)
  CIVICLENS_MLFLOW_UC_SCHEMA    optional "catalog.schema": store traces in Unity Catalog Delta tables (also needs
                                MLFLOW_TRACING_SQL_WAREHOUSE_ID). Without it, traces use the experiment's own storage.

mlflow is an optional dependency (pip install -e "api[mlflow]"); importing this module without it raises a clear error.
"""
from __future__ import annotations

import contextlib
import json
import os
from pathlib import Path

DEFAULT_EXPERIMENT = "/Shared/civiclens-investigator-eval"
CODE_CHECKS = ("verified_pass", "numeric_correct", "citations_valid")


def _mlflow():
    try:
        import mlflow
    except ImportError as e:      # pragma: no cover - exercised only without the optional extra
        raise SystemExit('--mlflow needs the optional dependency: pip install -e "api[mlflow]"') from e
    return mlflow


class EvalTracker:
    """Wraps one evaluation run. Use: t = EvalTracker(inv, which); with t.case(case) as c: ...; c.done(score); t.finish(...)."""

    def __init__(self, inv, which: str, snapshot_version: str, judge_model: str | None):
        mlflow = self.mlflow = _mlflow()
        from mlflow.entities import SpanType
        self.SpanType, self.inv, self.which = SpanType, inv, which
        self.trace_ids: dict[str, str] = {}
        name = os.environ.get("CIVICLENS_MLFLOW_EXPERIMENT", DEFAULT_EXPERIMENT)
        uc = os.environ.get("CIVICLENS_MLFLOW_UC_SCHEMA", "").strip()
        if uc:
            from mlflow.entities.trace_location import UnityCatalog
            catalog, schema = uc.split(".", 1)
            exp = mlflow.set_experiment(experiment_name=name, trace_location=UnityCatalog(catalog_name=catalog, schema_name=schema))
        else:
            exp = mlflow.set_experiment(experiment_name=name)
        self.experiment_name, self.experiment_id, self.storage = name, exp.experiment_id, ("unity_catalog" if uc else "experiment")
        mlflow.anthropic.autolog()                       # model turns and the judge call become spans; nothing else is patched
        # Tool execution and verification are plain functions: trace them for the length of this run only, then restore them.
        self._orig = {"run_tool": inv.run_tool, "verify": inv.verify}
        inv.run_tool = mlflow.trace(name="run_tool", span_type=SpanType.TOOL)(inv.run_tool)
        inv.verify = mlflow.trace(name="verify", span_type=SpanType.EVALUATOR)(inv.verify)
        self.run = mlflow.start_run(run_name=f"investigator-{which}")
        mlflow.set_tags({"eval_set": which, "snapshot_version": str(snapshot_version), "model": inv.MODEL, "judge": str(judge_model)})

    @contextlib.contextmanager
    def case(self, case: dict):
        mlflow = self.mlflow
        with mlflow.start_span(name=f"case {case['id']}", span_type=self.SpanType.CHAIN) as span:
            span.set_inputs({"case_id": case["id"], "category": case["cat"], "question": case["q"], "scope": dict(vars(case["scope"]))})
            handle = _Case(span)
            try:
                yield handle
            finally:
                if handle.outputs is None:
                    span.set_outputs({"error": "the case did not finish"})
            self.trace_ids[case["id"]] = span.trace_id

    def feedback(self, case_id: str, score: dict) -> None:
        """Attach the verdicts evaluate.py computed to the case's trace. Called after the trace is closed."""
        from mlflow.entities import AssessmentSource, AssessmentSourceType
        trace_id = self.trace_ids.get(case_id)
        if not trace_id:
            return
        code = AssessmentSource(source_type=AssessmentSourceType.CODE, source_id="civiclens_api.evaluate.score_case")
        judge = AssessmentSource(source_type=AssessmentSourceType.LLM_JUDGE, source_id="civiclens_api.evaluate.judge")
        try:
            for name in CODE_CHECKS:
                if score.get(name) is not None:
                    self.mlflow.log_feedback(trace_id=trace_id, name=name, value=bool(score[name]), source=code)
            flags = score.get("unsupported_list") or []
            self.mlflow.log_feedback(trace_id=trace_id, name="judge_pass", value=score.get("unsupported_claims", 0) == 0, source=judge,
                                     rationale="; ".join(str(f) for f in flags)[:500] or None)
        except Exception as e:  # noqa: BLE001 - an assessment that cannot be stored must not lose the evaluation itself
            print(f"mlflow: could not attach assessments to {case_id}: {type(e).__name__}")

    def finish(self, summary: dict, results: list[dict], out: Path) -> dict:
        mlflow = self.mlflow
        self.inv.run_tool, self.inv.verify = self._orig["run_tool"], self._orig["verify"]
        mlflow.flush_trace_async_logging()
        for r in results:
            if r.get("score"):
                self.feedback(r["id"], r["score"])
        mlflow.log_params({k: summary[k] for k in ("model", "judge", "snapshot_version", "set", "cases")})
        metrics = {k: float(summary[k]) for k in ("passed", "verified_passed", "numeric_cases", "numeric_correct", "citation_failures",
                                                    "judge_errors", "prose_sentences_removed", "misconduct_language_cases",
                                                    "regenerations", "tokens_in", "tokens_out", "est_usd")}
        n = max(1, summary["cases"])
        metrics.update(verified_pass_rate=summary["verified_passed"] / n, judge_pass_rate=summary["passed"] / n)
        for cat, c in summary["by_category"].items():
            metrics[f"verified_pass_rate.{cat}"] = c["vpass"] / max(1, c["n"])
        mlflow.log_metrics(metrics)
        rows = [{"id": r["id"], "category": r["cat"], "verified_pass": bool(r.get("score", {}).get("verified_pass")), "judge_pass": bool(r["pass"]),
                 "refs_found": r.get("score", {}).get("refs_found"), "refs_total": r.get("score", {}).get("refs_total"),
                 "tool_calls": r.get("score", {}).get("tool_calls"), "seconds": r.get("seconds"), "trace_id": self.trace_ids.get(r["id"], ""),
                 "error": r.get("error", "")} for r in results]
        mlflow.log_table({k: [row[k] for row in rows] for k in rows[0]} if rows else {"id": []}, artifact_file="cases.json")
        for name in ("results.json", "results.md"):
            if (out / name).exists():
                mlflow.log_artifact(str(out / name))
        run_id = self.run.info.run_id
        mlflow.end_run()
        # What a reader needs to find the run again. The tracking host is deliberately not written: it identifies the workspace.
        record = {"mlflow_version": mlflow.__version__, "experiment": self.experiment_name, "experiment_id": self.experiment_id,
                  "run_id": run_id, "trace_storage": self.storage, "traces_logged": len(self.trace_ids), "cases": summary["cases"],
                  "set": self.which, "run_utc": summary["run_utc"],
                  "tracking": "databricks" if str(mlflow.get_tracking_uri()).startswith("databricks") else "local"}
        (out / "mlflow.json").write_text(json.dumps(record, indent=1) + "\n")
        return record


class _Case:
    def __init__(self, span):
        self.span, self.outputs = span, None

    def done(self, score: dict | None = None, error: str | None = None) -> None:
        if error:
            self.outputs = {"error": error}
        else:
            keep = ("verified_pass", "pass", "numeric_correct", "refs_found", "refs_total", "citations_valid", "unverified_facts",
                    "unsupported_claims", "insufficient_evidence", "regenerated", "tool_calls", "tokens_in", "tokens_out")
            self.outputs = {k: score.get(k) for k in keep}
        self.span.set_outputs(self.outputs)
