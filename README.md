# CivicLens AI — Federal IT Spending Intelligence & Investigation

[![tests](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/workflows/tests.yml/badge.svg)](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/workflows/tests.yml) [![deploy](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/workflows/deploy.yml/badge.svg)](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/workflows/deploy.yml)

**Where did $109.8 billion of federal IT contract money go, what looks statistically unusual, and can an AI explain it without making anything up?**

CivicLens answers that on real USAspending.gov records for six civilian agencies (FY2022–FY2026): a Databricks lakehouse, an
explainable anomaly engine that was independently re-validated, and a Claude-powered investigator whose every number is
re-verified by the server against the SQL it ran. Every claim in this README links to the CI run that produced it.

<p>
<a href="https://civiclens-ai-smoky.vercel.app"><b>▶ Open the live site</b></a> (no login) ·
<a href="docs/demo/civiclens-demo.mp4"><b>Watch the 2-minute demo</b></a> (recorded automatically on every deploy) ·
<a href="docs/ACCEPTANCE.md"><b>Acceptance report</b></a> · <a href="docs/DECISIONS.md">Design decisions</a>
</p>

<table>
<tr>
<td width="50%"><a href="docs/screenshots/01-overview.png"><img src="docs/screenshots/01-overview.png" alt="Overview: obligations in scope, award-years, top recipient share, flagged anomalies, obligations by fiscal year and by agency"></a><br><sub><b>Overview</b> — $109.83B across 68,587 award-years, with every KPI reproducible from one published SQL query.</sub></td>
<td width="50%"><a href="docs/screenshots/04-anomaly-lab.png"><img src="docs/screenshots/04-anomaly-lab.png" alt="Anomaly Lab: flagged awards with detector, score, threshold and peer group size, and a Why? button per row"></a><br><sub><b>Anomaly Lab</b> — each flag carries its peer group, baseline, score and threshold; “Why?” traces it to raw transactions.</sub></td>
</tr>
<tr>
<td><a href="docs/screenshots/06-investigator.png"><img src="docs/screenshots/06-investigator.png" alt="AI Investigator: facts table computed by SQL and verified, interpretation kept separate, citations to USAspending award pages"></a><br><sub><b>AI Investigator</b> — facts (verified), interpretation and limits are kept apart; award ids link to USAspending.</sub></td>
<td><a href="docs/demo/civiclens-demo.mp4"><img src="docs/demo/civiclens-demo-preview.gif" alt="20-second preview of the automated demo recording"></a><br><sub><b>Demo preview</b> — first 20 s of the captioned walkthrough; the full MP4 is in <code>docs/demo/</code>.</sub></td>
</tr>
</table>

## Try it in two minutes

1. Open **https://civiclens-ai-smoky.vercel.app**. Pick *Veterans Affairs* and *FY2025* in the scope bar — the URL changes, every panel follows.
2. **Anomaly Lab** → click **Why?** on the top row: the peer group, the median it was compared with, the score and the threshold, and the raw transactions behind the number.
3. **AI Investigator** → ask *“Which VA recipient grew the most in FY2025 versus FY2024, and by how much?”* Watch the progress steps (they are real server events), then read the **Facts** table: every row names the query that produced it and was re-checked by the server before you saw it.
4. **Methodology** → the SQL behind each endpoint, the reconciliation against USAspending, and the anomaly math.

Live answers take 10–40 s and are rate-limited (8 per hour per visitor, 120 per day) to stay inside a fixed monthly budget; questions
that were asked before are served from cache and say so.

## Why it is built this way

- **Numbers you can audit, not a chatbot.** The model never writes a number the server cannot find in the rows of the tool call it
  cites; sentences with untraceable numbers are removed before the answer is shown. Reference values in the evaluation are computed
  by SQL at run time, never hard-coded, and the holdout set was written independently and never tuned on.
- **Anomalies are comparisons, not accusations.** Three deterministic detectors (robust z-score on award size, HHI recipient
  concentration, year-over-year growth) with their peer group and baseline attached; an independent NumPy re-implementation reproduces
  the flagged sets exactly. The investigator refuses conduct language by construction.
- **One SQL, two engines.** The same Bronze → Silver → Gold SQL runs on Databricks serverless (Delta, Unity Catalog) and on DuckDB; row
  counts, rejects, flags and total obligations agree to the cent. The published snapshot is an immutable, sha256-verified release asset.
- **Evidence is produced by the pipeline, not written by hand.** Ingest manifests, reconciliation against the source, Databricks parity,
  anomaly validation, evaluation results, security scans and live browser tests are all committed by the workflows that ran them.

![architecture](docs/architecture.svg)

**Live site:** https://civiclens-ai-smoky.vercel.app · **API:** https://civiclens-api.fly.dev · **Snapshot:** `v20261023-1` · **Release commit:** `7a2d939`

## What a reviewer can verify in five minutes

| Claim | Evidence (stamped with run id · commit · UTC · PASS/FAIL) |
|---|---|
| 30 agency×FY cells pulled from USAspending, 109,883 prime contract transactions, every cell's row count within 0.5% of the API's own count (26/30 exact), 50 sampled awards reconcile **to the cent** against the award's own transactions | [`evidence/ingest/report.md`](evidence/ingest/report.md), [`evidence/reconcile/report.md`](evidence/reconcile/report.md) — ingest run 39997561946 |
| The same Bronze/Silver/Gold SQL runs on **Databricks serverless (Spark, Delta, Unity Catalog)** and on DuckDB; row counts, Σ obligations ($109,830,250,044.05), rejects and flagged/scored counts are identical across engines | [`evidence/pipeline/databricks_run.md`](evidence/pipeline/databricks_run.md) — run 40005551673, Databricks job run 577799826358384 (link in the report) |
| The three anomaly detectors re-implemented independently in NumPy agree with the pipeline on all 46,497 scored award-years, 359 concentration cells and 21,017 recipient-years (0.0 relative score difference, identical flagged sets); sampled flagged records trace back to raw rows to the cent, with USAspending permalinks | [`evidence/anomalies/validation.md`](evidence/anomalies/validation.md) — run 40008893734 |
| AI investigator regression set (40 cases: factual, aggregation, comparison, anomaly explanation, no-evidence, ambiguous, adversarial, misconduct-baiting), scored two ways: **server-verifiable** (every reference number found among verified facts, no unverified facts, grounded prose, valid citations, correct refusals) and **+LLM judge** (Sonnet finds no unsupported claim) | [`evidence/eval/results.md`](evidence/eval/results.md) — run [47377556846](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/runs/47377556846) (2026-12-04, also logged to MLflow) · **38/40 server-verified**, 31/40 also pass the judge (a newer judge model and procedure than the October runs; see below), numeric 19/21 (six-run variance below), 0 citation failures, 0 misconduct language |
| **Independent holdout** (24 cases designed without seeing the regression set, references via independent SQL, never used to tune anything), reported separately | [`evidence/eval/holdout/results.md`](evidence/eval/holdout/results.md) — run [47377563558](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/runs/47377563558) (2026-12-04, also logged to MLflow) · **23/24 server-verified**, 20/24 also pass the judge, numeric 11/12, 0 citation failures |
| Security gate on every push: gitleaks over the full git history, pip-audit, npm audit; live access-control smoke after each deploy (CORS allowlist, input validation, no write methods, headers, advertised rate limits) | [`evidence/security/report.md`](evidence/security/report.md), [`evidence/deploy/report.md`](evidence/deploy/report.md) |
| Public deployment pinned to the snapshot above (image built with the sha256-verified release asset; `X-Snapshot-Version` on every response), Playwright e2e on desktop Chrome + Pixel 7 + axe WCAG 2.1 AA against the **live** site, automated demo recording | [`evidence/deploy/report.md`](evidence/deploy/report.md) — run [40115580863](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/runs/40115580863) · PASS · 21 live browser tests passed, 0 failed (desktop + Pixel 7 + axe), access-control smoke 10/10, captioned demo recorded automatically · [`docs/demo/civiclens-demo.mp4`](docs/demo/civiclens-demo.mp4) · [`docs/screenshots/`](docs/screenshots/) |

Full acceptance matrix with every milestone, run id and limitation: [`docs/ACCEPTANCE.md`](docs/ACCEPTANCE.md). Design decisions and
their reasons: [`docs/DECISIONS.md`](docs/DECISIONS.md).

## Scope

Six civilian agencies (VA, DHS, HHS, Treasury, Commerce, SSA), fiscal years 2022–2026, prime contract transactions
(award types A, B, C, D) whose PSC starts with `D` (IT and telecom services) or `70` (IT equipment and software).
FY2022–FY2025 are settled; FY2026 ended Sep 30, 2026 and is labelled **preliminary** everywhere it appears.

## How it works

1. **Ingest** (`ingest/`, GitHub Actions): one bulk-download job per agency×FY cell with retries, timeouts and
   manifests (sha256, API count, rows). The USAspending API de-duplicates identical download requests and returns an
   older job; the worker detects that from the file timestamp and re-requests with a proven-equivalent split window.
   An independent reconciliation re-counts every cell, re-sums 50 sampled awards and compares agency-year totals.
2. **Lakehouse** (`lakehouse/`): one set of SQL files for DuckDB (tests, snapshot) and Spark (Databricks). Silver
   types, de-duplicates and derives the fiscal year, with a rejects table that says why; Gold is a set of SUMs over
   Silver, so Gold reconciles to Silver by construction (tested). A 10-check DQ gate must pass before anything is
   published. The Databricks job (serverless, Unity Catalog `workspace` catalog, package delivered as a wheel on a
   Volume) writes Delta tables and is compared with the DuckDB build of the same raw artifact.
3. **Anomaly engine** (`lakehouse/civiclens_lakehouse/sql/anomalies.sql`): deterministic SQL, every flagged row
   carries its peer group, baseline, score, threshold and limits.
   *large_award* — robust z-score on log10 obligations within (agency, 2-char PSC class, FY), ≥ 30 peers, z ≥ 3.5;
   *concentration* — Herfindahl index of recipient shares per cell, HHI ≥ 2500 with top share ≥ 50% or +1000 vs prior year;
   *recipient_growth* — ≥ 3× and ≥ $2M year-over-year from a base ≥ $500K. Flags are "statistically unusual relative to
   this comparison group" and are never presented as findings of wrongdoing; multi-year vehicles and consolidated buys
   are expected to appear.
4. **Snapshot** (`scripts/stamp_snapshot.py`, `publish-snapshot.yml`): the validated DuckDB is stamped with a version and
   uploaded as an immutable GitHub Release asset; `snapshot/latest.json` moves only after the released asset is
   re-downloaded and its sha256 re-verified. Rollback = re-promote an older version.
5. **API** (`api/`, FastAPI on Fly.io): read-only endpoints over the pinned snapshot, the published SQL behind each
   endpoint, CORS allowlist, security headers, `/healthz` with the snapshot version and DQ status.
6. **AI investigator** (`api/civiclens_api/investigator.py`, Claude Haiku with tool use): six read-only tools that are
   the dashboard's own query functions, locked to the dashboard scope; the model must answer through `final_answer`
   with `facts` (each tied to a tool call id, measure and entities), `citations` and `limits`. The server re-finds every
   fact in that tool call's rows (counts, shares, differences and totals must follow from the rows), strips any sentence
   whose numbers are not traceable, removes conduct language, regenerates once on failure and reports what it could
   not verify. Per-IP and global rate limits, a monthly token budget that falls back to cached answers, and no SQL,
   network or write tools.
7. **Site** (`web/`, Next.js 15 on Vercel): Overview, Agency Explorer, Anomaly Lab with "Why?" explanations,
   AI Investigator, Methodology (the SQL is published). Scope lives in the URL; empty, loading and error states are
   tested; desktop + mobile + accessibility e2e run against the live site after every deploy.

## Evaluation honesty

**Run-to-run variance is reported, not hidden.** The model is not deterministic; four consecutive runs on the same snapshot in October, and two in December on a newer snapshot, gave:

| | run 1 | run 2 | run 3 | run 4 (release) | run 5 (2026-12-03, MLflow) | run 6 (2026-12-04, MLflow) |
|---|---|---|---|---|---|---|
| Regression, server-verified / 40 | 35 ([40020404463](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/runs/40020404463)) | 34 ([40111814189](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/runs/40111814189)) | 35 ([40113049929](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/runs/40113049929)) | **36** ([40115576951](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/runs/40115576951)) | **36** ([47229556031](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/runs/47229556031)) | **38** ([47377556846](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/runs/47377556846)) |
| Regression, + LLM judge / 40 | 32 | 32 | 34 | 32 | 24 † | 31 ‡ |
| Holdout, server-verified / 24 | 24 ([40020407844](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/runs/40020407844)) | 24 ([40111816242](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/runs/40111816242)) | 23 ([40113051727](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/runs/40113051727)) | 23 ([40115578916](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/runs/40115578916)) | not re-run | 23 ([47377563558](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/runs/47377563558)) |
| Holdout, + LLM judge / 24 | 19 | 19 | 18 | 20 | not re-run | 20 ‡ |

† Run 5 used a different judge. The October judge model (`claude-sonnet-4-5`) is no longer served, so run 5 was judged by
`claude-sonnet-5-5`, which flagged unsupported wording in 12 of the 36 server-verified answers where the old judge flagged about 4.
The judge column is therefore not comparable across that line; the server-verified row is, because it does not involve the judge.
Run 5 also used the 2026-11-30 snapshot and changed no investigator code, prompts or scoring rules.

‡ Run 6 followed two changes made after reading run 5's flags case by case (`docs/DECISIONS.md`, 2026-12-03): one new investigator
rule (stop when the numbers are stated; no closing sentence that characterises the result), and a judge procedure change (it must
check each sentence against its existing "not unsupported" list first and label each remaining flag with its kind; the list is
unchanged, every flag still counts, nothing is filtered in code). Server-side verification rules, references, tolerances and
thresholds did not change. The regression set is the one those changes were made against, so its 38 and 31 are in-sample; the
holdout set was not used for them and came out at 23/24 and 20/24, with numeric correctness 11/12 (12/12 in October).

Between runs the investigator code changed (context records, growth definition, output budget; `docs/DECISIONS.md`); the scoring
rules and references did not. Citation failures and misconduct language were 0 in every run. The remaining failures move between
cases from run to run (over-cautious "insufficient evidence" refusals, a growth question answered on a different basis, a trend
question answered partially) — a model-behaviour limit, not a verifier gap, and stated as such.

- Reference values are computed by SQL at evaluation time, never hard-coded; a case passes numerically only if every
  reference value appears among the facts that survived server-side verification, with matching entities.
- Results are committed as they happened, failures included, with the judge's flags listed per case.
- The holdout set was written by a separate agent that never saw the regression cases and uses its own SQL for
  references; it is reported separately and is not used for tuning.
- Thresholds, tolerances and scoring rules were not relaxed to pass; the two changes to evaluation references are
  recorded in `docs/DECISIONS.md` with the reason.

### MLflow tracing and evaluation (optional)

The evaluation can also be logged to MLflow, so the runs sit where a Databricks team looks for them. `evaluate.py --mlflow`
records one MLflow run per evaluation and one trace per case:

```
case C1                       the question, its scope and the verdict
  ├─ claude messages.create   each model turn (prompt, tool calls, tokens), via mlflow.anthropic autologging
  ├─ run_tool                 each SQL tool the model called: arguments in, rows out
  ├─ verify                   the server-side check of every fact against those rows
  └─ judge                    the second model's unsupported-claim review
```

The verdicts the evaluation already computes are attached to each trace as assessments (`verified_pass`, `numeric_correct`,
`citations_valid` from code, `judge_pass` from the LLM judge). The run carries the summary as params and metrics, plus
`results.json`, `results.md` and a per-case table. MLflow only records: nothing is scored differently, and a test asserts the
logged metrics equal the committed results. It is used by the evaluation harness only; the public API never imports it.

```bash
pip install -e "api[mlflow]"
MLFLOW_TRACKING_URI=databricks python -m civiclens_api.evaluate --set regression --mlflow   # or the eval workflow with mlflow=true
```

**Evidence status:** live. Evaluation runs are logged to MLflow on the Databricks workspace, in the experiment
`/Shared/civiclens-investigator-eval`: the 2026-12-04 regression run ([47377556846](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/runs/47377556846), 40 traces) and holdout run
([47377563558](https://github.com/sagarmodha9-dotcom/civiclens-ai/actions/runs/47377563558), 24 traces), and the 2026-12-03 regression run before them. Experiment id, run id and trace count
are in [`evidence/eval/mlflow.json`](evidence/eval/mlflow.json) and [`evidence/eval/holdout/mlflow.json`](evidence/eval/holdout/mlflow.json)
(the workspace host is deliberately not stored). The logged metrics are the same numbers as the committed `results.json` for each
run. Also covered by tests against a local MLflow store. Traces use the experiment's own storage, not Unity Catalog trace tables.

## Run it

```bash
pip install -e "ingest[test]" -e "lakehouse[test]" -e "api[test]"
(cd ingest && pytest -q) && (cd lakehouse && PYTHONPATH=tests pytest -q) && (cd api && pytest -q)
python -m civiclens_lakehouse.pipeline --raw data/raw --db build/civiclens.duckdb      # build a snapshot from raw cells
CIVICLENS_SNAPSHOT=build/civiclens.duckdb uvicorn civiclens_api.main:app --app-dir api  # serve it
cd web && NEXT_PUBLIC_API_URL=http://localhost:8000 npm run dev                        # site
```
Workflows: `ingest.yml` → `lakehouse.yml` / `validate-anomalies.yml` / `eval.yml` (`set=regression|holdout`) →
`publish-snapshot.yml` → `deploy.yml`. `tests.yml` runs unit, web build and the security gate on every push.

## Costs

Fly.io shared-cpu-1x 512 MB always-on + 1 GB volume (≈ $3–5/month), Vercel Hobby (free), Databricks Free Edition
(free), Anthropic API capped at $10/month in the console with a $5/month in-app budget (a full 40-case evaluation costs
about $0.65), GitHub Actions (free tier).

## Limitations (ranked; details in [`docs/ACCEPTANCE.md`](docs/ACCEPTANCE.md))

1. The investigator is not deterministic: 34–38 of 40 regression and 23–24 of 24 holdout cases pass server verification (six
   regression runs, five holdout runs). The failures are incomplete answers (mostly over-cautious refusals); numbers the server cannot trace are never shown.
2. The LLM judge flags explanatory wording in some cases per run (about 4 of 40 with the October judge, 12 of 40 with the stricter
   December one); it is reported separately as a second model's opinion.
3. Live answers take 10–40 s and are rate-limited to a fixed monthly budget; repeated questions are served from cache and labelled.
4. Treasury FY2023–FY2026 row counts are 1–6 short of the API count (≤ 0.21%); the dollar deltas sit only on those cells.
5. FY2026 is preliminary; Databricks Free Edition (no custom catalog); one Fly.io machine (~30 s redeploy gap).

## Feedback

Found a wrong number, a confusing answer, or a question it should handle?
[Open an issue](https://github.com/sagarmodha9-dotcom/civiclens-ai/issues/new) and include the question you asked.

## License

MIT — see [LICENSE](LICENSE).
