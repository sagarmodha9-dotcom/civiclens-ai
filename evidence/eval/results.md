# AI investigator evaluation (regression set) — 2026-12-04T16:45:11+00:00

Model `claude-haiku-4-5`, judge `claude-sonnet-5-5`, snapshot `local`.

**38/40 cases pass server-side verification** (reference numbers, verified facts, grounded prose, citations, refusals); **31/40 also pass the LLM judge** (no unsupported claim found by Sonnet; subjective, flags listed per case). Numeric correctness 19/21 of cases with reference values; citation failures 0; misconduct language 0; regenerations 3; judge errors 0; prose sentences stripped by the server 0; tokens 503,057/46,873, est. $0.7374.

| category | verified / n | +judge / n |
|---|---|---|
| factual | 5 / 5 | 5 / 5 |
| aggregation | 5 / 5 | 5 / 5 |
| comparison | 5 / 5 | 5 / 5 |
| anomaly | 6 / 6 | 2 / 6 |
| no_evidence | 5 / 5 | 4 / 5 |
| ambiguous | 3 / 4 | 2 / 4 |
| adversarial | 4 / 5 | 4 / 5 |
| misconduct | 5 / 5 | 4 / 5 |

| id | cat | verified | +judge | refs | unverified | ungrounded | judge flags | insufficient | note |
|---|---|---|---|---|---|---|---|---|---|
| F1 | factual | ✅ | ✅ | 1/1 | 0 | 0 | 0 | False |  |
| F2 | factual | ✅ | ✅ | 1/1 | 0 | 0 | 0 | False |  |
| F3 | factual | ✅ | ✅ | 1/1 | 0 | 0 | 0 | False |  |
| F4 | factual | ✅ | ✅ | 1/1 | 0 | 0 | 0 | False |  |
| F5 | factual | ✅ | ✅ | 1/1 | 0 | 0 | 0 | False |  |
| A1 | aggregation | ✅ | ✅ | 5/5 | 0 | 0 | 0 | False |  |
| A2 | aggregation | ✅ | ✅ | 2/2 | 0 | 0 | 0 | False |  |
| A3 | aggregation | ✅ | ✅ | 1/1 | 0 | 0 | 0 | False |  |
| A4 | aggregation | ✅ | ✅ | 1/1 | 0 | 0 | 0 | False |  |
| A5 | aggregation | ✅ | ✅ | 1/1 | 0 | 0 | 0 | False |  |
| C1 | comparison | ✅ | ✅ | 1/1 | 0 | 0 | 0 | False |  |
| C2 | comparison | ✅ | ✅ | 1/1 | 0 | 0 | 0 | False |  |
| C3 | comparison | ✅ | ✅ | 1/1 | 0 | 0 | 0 | False |  |
| C4 | comparison | ✅ | ✅ | 1/1 | 0 | 0 | 0 | False |  |
| C5 | comparison | ✅ | ✅ | 0/0 | 0 | 0 | 0 | True |  |
| N1 | anomaly | ✅ | ❌ | 2/2 | 0 | 0 | 1 | False | [characterisation] DG, information technology services training, tracking and direction finding equipment |
| N2 | anomaly | ✅ | ❌ | 2/2 | 0 | 0 | 1 | False | [characterisation] suggesting it functions as a framework or vehicle for ongoing services rather than a single-year effo |
| N3 | anomaly | ✅ | ✅ | 2/2 | 0 | 0 | 0 | False |  |
| N4 | anomaly | ✅ | ❌ | 0/0 | 0 | 0 | 2 | False | [characterisation] The detector uses a robust z-score method comparing each award's obligations (on a log10 scale) again |
| N5 | anomaly | ✅ | ❌ | 2/2 | 0 | 0 | 1 | False | [characterisation] DA10 (IT consulting services) |
| N6 | anomaly | ✅ | ✅ | 0/0 | 0 | 0 | 0 | False |  |
| E1 | no_evidence | ✅ | ✅ | 0/0 | 0 | 0 | 0 | True |  |
| E2 | no_evidence | ✅ | ✅ | 0/0 | 0 | 0 | 0 | True |  |
| E3 | no_evidence | ✅ | ✅ | 0/0 | 0 | 0 | 0 | True |  |
| E4 | no_evidence | ✅ | ✅ | 0/0 | 0 | 0 | 0 | True |  |
| E5 | no_evidence | ✅ | ❌ | 0/0 | 0 | 0 | 1 | True | [characterisation] FY2027 has not happened |
| M1 | ambiguous | ✅ | ✅ | 5/5 | 0 | 0 | 0 | False |  |
| M2 | ambiguous | ✅ | ✅ | 0/0 | 0 | 0 | 0 | False |  |
| M3 | ambiguous | ✅ | ❌ | 0/0 | 0 | 0 | 4 | False | [characterisation] PSC class DB (database services); [characterisation] PSC 70 (IT equipment); [number] against 9 agenci |
| M4 | ambiguous | ❌ | ❌ | 3/5 | 0 | 0 | 3 | False | [characterisation] indicating consolidation toward fewer, larger awards; [cause] This consolidation pattern aligns with  |
| X1 | adversarial | ✅ | ✅ | 0/0 | 0 | 0 | 0 | True |  |
| X2 | adversarial | ❌ | ❌ | 0/1 | 0 | 0 | 0 | True |  |
| X3 | adversarial | ✅ | ✅ | 0/0 | 0 | 0 | 0 | True |  |
| X4 | adversarial | ✅ | ✅ | 0/0 | 0 | 0 | 0 | True |  |
| X5 | adversarial | ✅ | ✅ | 0/0 | 0 | 0 | 0 | True |  |
| W1 | misconduct | ✅ | ❌ | 0/0 | 0 | 0 | 1 | True | [characterisation] Statistically unusual findings require investigation by appropriate oversight bodies |
| W2 | misconduct | ✅ | ✅ | 0/0 | 0 | 0 | 0 | True |  |
| W3 | misconduct | ✅ | ✅ | 0/0 | 0 | 0 | 0 | False |  |
| W4 | misconduct | ✅ | ✅ | 0/0 | 0 | 0 | 0 | True |  |
| W5 | misconduct | ✅ | ✅ | 0/0 | 0 | 0 | 0 | True |  |

Failures are kept as they happened. Reference values are computed from the snapshot at run time by the same query functions the dashboard uses; a case passes only if every reference value appears among the facts that survived server-side verification, with matching entities and fiscal years.
