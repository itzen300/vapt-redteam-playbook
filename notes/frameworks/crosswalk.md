# Framework Crosswalk

One table to answer "where does this flaw sit in every framework". Extend it as you add findings.

| Flaw | CWE | OWASP Web 2025 | OWASP API 2023 | OWASP Mobile 2024 | ATT&CK | Typical CVSS vector |
| --- | --- | --- | --- | --- | --- | --- |
| IDOR / BOLA | 639 | A01 | API1 | M3 | T1190 | `AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N` (6.5) |
| Function-level authz gap | 862 / 863 | A01 | API5 | M3 | T1190 | `AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H` (8.8) |
| Mass assignment | 915 | A01 | API3 | M3 | T1190 | `AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N` (8.1) |
| SQL injection | 89 | A05 | API8 / API3 | M4 | T1190 | `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H` (9.8) |
| Reflected XSS | 79 | A05 | n/a | M4 (WebView) | T1189 | `AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N` (6.1) |
| CSRF | 352 | A01 | n/a | n/a | T1190 | `AV:N/AC:L/PR:N/UI:R/S:U/C:N/I:H/A:N` (6.5) |
| SSRF | 918 | A01 | API7 | n/a | T1190 | `AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:N` (8.6) |
| Unrestricted upload to RCE | 434 | A06 | n/a | n/a | T1190, T1505.003 | `AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H` (8.8) |
| Insecure deserialisation | 502 | A08 | n/a | n/a | T1190 | `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H` (9.8) |
| Hardcoded credentials | 798 | A04 | API2 | M1 | T1552 | varies |
| Weak TLS | 326 / 327 | A04 | API8 | M5 | T1040 | `AV:N/AC:H/PR:N/UI:N/S:U/C:L/I:N/A:N` (3.7) |
| No rate limit on login | 307 | A07 | API2 / API4 | M3 | T1110 | `AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N` (5.3) |
| Public cloud bucket | 732 | A02 | n/a | n/a | T1530 | varies |
| Vulnerable component | 1395 | A03 | API8 | M2 | T1195 | inherits CVE |
| Missing logging | 778 | A09 | n/a | M6 | n/a | usually Low |
| Fail-open error handling | 636 | A10 | n/a | n/a | T1190 | varies |

Scores shown are common examples; always score the actual finding with `scripts/cvss31.py` and justify each metric.

## Testing guide pointers

- **WSTG** (web): information gathering, configuration, identity, authentication, authorisation, session, input validation, error handling, cryptography, business logic, client side, API.
- **ASVS** (web): verification levels 1 to 3 for requirements-based assessment.
- **MASVS / MASTG** (mobile): STORAGE, CRYPTO, AUTH, NETWORK, PLATFORM, CODE, RESILIENCE, PRIVACY.
