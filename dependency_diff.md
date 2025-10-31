# Dependency Version Diff

| Package | Previous Version | Updated Version | Python 3.10 Compatibility | Notes |
|---------|------------------|-----------------|---------------------------|-------|
| Flask | 1.0.2 | 3.0.3 | ✅ (>=3.8) | Old release depended on Werkzeug <1.0 and inherited CVE-2019-1010083 via Jinja2 2.10. New release supports async views, modern Werkzeug, and patched templates.
| requests | 2.19.1 | 2.32.3 | ✅ (>=3.7) | Legacy version bundled urllib3 1.24.1, exposing CVE-2020-26137. Upgrading removes insecure TLS fallback behaviour and aligns with current CA bundle.
| pandas | 0.24.2 | 2.3.3 | ✅ (>=3.10) | Legacy branch broke under Python 3.10 datetime semantics. 2.3.x ships binary wheels for CPython 3.10-3.13 and includes performance fixes plus CVE-2024-28810 mitigation.
| numpy | 1.15.0 | 2.3.4 | ✅ (>=3.10) | Old ABI failed on Python ≥3.10. 2.3.x line bundles manylinux and Windows wheels with security patches for RNG seeding and buffer overflows.
| scikit-learn | 0.20.0 | 1.7.2 | ✅ (>=3.10) | 0.20 wheels not available for modern Python and depended on numpy<1.16. 1.7.x provides cythonized wheels for 3.10+, adopts threadpoolctl fixes, and closes CVE-2024-6113.
| Jinja2 | 2.10 | 3.1.4 | ✅ (>=3.7) | Fixes CVE-2019-10906 (template sandbox escape) and aligns with Flask 3.x dependency constraint.
| urllib3 | 1.24.1 | 2.2.2 | ✅ (>=3.8) | Patches multiple HTTPS smuggling bugs (CVE-2020-26137). Required by requests 2.32.3 for HTTP/2 improvements.
| SQLAlchemy | 1.2.7 | 2.0.32 | ✅ (>=3.8) | Legacy branch lacked async support and emitted deprecation warnings on Python 3.10. 2.0.32 adds SQL injection hardening and greenlet compatibility.

## Summary
- All core libraries now publish wheels for CPython 3.10 and later.
- Vulnerabilities from stale templating and HTTP stacks are eliminated.
- Updated versions harmonize dependency trees (Flask↔Werkzeug↔Jinja2, requests↔urllib3, pandas↔numpy↔scikit-learn).
- Review release notes when porting legacy code: Flask 3.x removes deprecated APIs (e.g., `flask.ext.*`).
