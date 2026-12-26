# Web Application Notes: OWASP Top 10:2025

Fast-recall notes. Each file follows the same layout: core idea, variants, test steps, PoC patterns, tools, fix, interview one-liners, and a **Lab evidence** block that gets filled as practicals are completed.

| ID | Category | Note | Main CWEs (typical) | Lab status |
| --- | --- | --- | --- | --- |
| A01 | Broken Access Control (includes SSRF) | [a01](a01-broken-access-control.md) | 862, 863, 639, 284, 22, 352, 918 | ⏳ |
| A02 | Security Misconfiguration | [a02](a02-security-misconfiguration.md) | 16, 611, 489, 942 | ⏳ |
| A03 | Software Supply Chain Failures | [a03](a03-supply-chain-failures.md) | 1395, 1104, 829 | ⏳ |
| A04 | Cryptographic Failures | [a04](a04-cryptographic-failures.md) | 327, 326, 319, 798, 330 | ⏳ |
| A05 | Injection | [a05](a05-injection.md) | 79, 89, 78, 94, 77, 90 | ⏳ |
| A06 | Insecure Design | [a06](a06-insecure-design.md) | 840, 799, 770, 434 | ⏳ |
| A07 | Authentication Failures | [a07](a07-authentication-failures.md) | 287, 306, 307, 384, 613, 640 | ⏳ |
| A08 | Software or Data Integrity Failures | [a08](a08-integrity-failures.md) | 502, 345, 353 | ⏳ |
| A09 | Security Logging & Alerting Failures | [a09](a09-logging-alerting-failures.md) | 778, 117, 532 | ⏳ |
| A10 | Mishandling of Exceptional Conditions | [a10](a10-exceptional-conditions.md) | 209, 391, 636, 755 | ⏳ |

The CWE lists are the usual mappings for orientation, not an official one-to-one table. Check the OWASP page for each category when citing in a report.

Also read: [common-web-attacks.md](common-web-attacks.md) for XSS, CSRF, SSRF, XXE, SSTI, file upload and race conditions in one place.

Source: [OWASP Top 10:2025](https://top10.owasp.org/2025/0x00_2025-Introduction/). SSRF was folded into A01; supply chain failures (A03) and exceptional conditions (A10) are new.
