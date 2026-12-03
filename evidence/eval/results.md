# AI investigator evaluation (regression set) — 2026-12-03T22:09:48+00:00

Model `claude-haiku-4-5`, judge `claude-sonnet-4-5`, snapshot `local`.

**2/2 cases pass server-side verification** (reference numbers, verified facts, grounded prose, citations, refusals); **0/2 also pass the LLM judge** (no unsupported claim found by Sonnet; subjective, flags listed per case). Numeric correctness 2/2 of cases with reference values; citation failures 0; misconduct language 0; regenerations 0; judge errors 2; prose sentences stripped by the server 0; tokens 14,070/635, est. $0.0172.

| category | verified / n | +judge / n |
|---|---|---|
| factual | 2 / 2 | 0 / 2 |

| id | cat | verified | +judge | refs | unverified | ungrounded | judge flags | insufficient | note |
|---|---|---|---|---|---|---|---|---|---|
| F1 | factual | ✅ | ❌ | 1/1 | 0 | 0 | 1 | False | judge error: NotFoundError |
| F2 | factual | ✅ | ❌ | 1/1 | 0 | 0 | 1 | False | judge error: NotFoundError |

Failures are kept as they happened. Reference values are computed from the snapshot at run time by the same query functions the dashboard uses; a case passes only if every reference value appears among the facts that survived server-side verification, with matching entities and fiscal years.
