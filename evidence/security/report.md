# Security gate — **PASS**

GitHub run `47377558248` · commit `91c574d874d2` · 2026-12-04T16:35:39+00:00

- gitleaks over the full git history (`--log-opts=--all`): 0 finding(s)
- pip-audit (dependencies of api, lakehouse, ingest; 60 packages audited): 0 vulnerable package(s) 
- npm audit (web, production dependencies): {"info": 0, "low": 0, "moderate": 1, "high": 0, "critical": 0, "total": 1}
- all scanners produced a report: True

Rate limits in production: per-IP hourly and global daily caps on the investigator, a monthly token budget that switches to cached answers, read-only tools only (no SQL tool, no network, no writes), and all secrets provided via GitHub Actions secrets / Fly secrets — never in source.
