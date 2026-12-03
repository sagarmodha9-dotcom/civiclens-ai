# AI investigator evaluation (regression set) — 2026-12-03T23:35:38+00:00

Model `claude-haiku-4-5`, judge `claude-sonnet-5-5`, snapshot `local`.

**2/2 cases pass server-side verification** (reference numbers, verified facts, grounded prose, citations, refusals); **2/2 also pass the LLM judge** (no unsupported claim found by Sonnet; subjective, flags listed per case). Numeric correctness 2/2 of cases with reference values; citation failures 0; misconduct language 0; regenerations 0; judge errors 0; prose sentences stripped by the server 0; tokens 14,036/583, est. $0.017.

| category | verified / n | +judge / n |
|---|---|---|
| factual | 2 / 2 | 2 / 2 |

| id | cat | verified | +judge | refs | unverified | ungrounded | judge flags | insufficient | note |
|---|---|---|---|---|---|---|---|---|---|
| F1 | factual | ✅ | ✅ | 1/1 | 0 | 0 | 0 | False |  |
| F2 | factual | ✅ | ✅ | 1/1 | 0 | 0 | 0 | False |  |

Failures are kept as they happened. Reference values are computed from the snapshot at run time by the same query functions the dashboard uses; a case passes only if every reference value appears among the facts that survived server-side verification, with matching entities and fiscal years.
