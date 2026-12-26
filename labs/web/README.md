# Web Lab

## Targets

| Target | Purpose | URL after start |
| --- | --- | --- |
| OWASP Juice Shop | Modern JS app with many flaw classes | http://127.0.0.1:3000 |
| DVWA | Classic PHP flaws, adjustable difficulty | http://127.0.0.1:8081 (default login `admin` / `password`, then "Create / Reset Database") |

Both are intentionally vulnerable and bound to localhost only.

```bash
docker compose -f labs/web/docker-compose.yml up -d
docker compose -f labs/web/docker-compose.yml down        # stop and remove
```

## Tooling

Kali Linux VM with Burp Suite, Firefox profile configured for the Burp proxy, ffuf, Nikto, Nuclei, sqlmap, testssl.sh.

## Test plan (tick as done, attach finding IDs)

| # | Area | Test | Notes file | Finding ID | Done |
| --- | --- | --- | --- | --- | --- |
| 1 | A01 | IDOR between two users (baskets, profiles) | [a01](../../notes/web/a01-broken-access-control.md) | | ☐ |
| 2 | A01 | Admin function reachable by normal user | a01 | | ☐ |
| 3 | A01 | CSRF on password change (DVWA) | a01 | | ☐ |
| 4 | A01 | Path traversal / file read | [common](../../notes/web/common-web-attacks.md) | | ☐ |
| 5 | A02 | Exposed files, directory listing, headers, CORS | [a02](../../notes/web/a02-security-misconfiguration.md) | | ☐ |
| 6 | A03 | Component versions and SCA scan | [a03](../../notes/web/a03-supply-chain-failures.md) | | ☐ |
| 7 | A04 | Hash cracking, TLS review, hardcoded secrets | [a04](../../notes/web/a04-cryptographic-failures.md) | | ☐ |
| 8 | A05 | SQL injection (login, search) | [a05](../../notes/web/a05-injection.md) | | ☐ |
| 9 | A05 | Reflected, stored, DOM XSS | a05 | | ☐ |
| 10 | A05 | OS command injection (DVWA) | a05 | | ☐ |
| 11 | A06 | Business logic (basket, coupon, race) | [a06](../../notes/web/a06-insecure-design.md) | | ☐ |
| 12 | A06 | File upload to code execution (DVWA) | a06 | | ☐ |
| 13 | A07 | Lockout, enumeration, reset flow, session handling | [a07](../../notes/web/a07-authentication-failures.md) | | ☐ |
| 14 | A08 | Tampered state or serialised data | [a08](../../notes/web/a08-integrity-failures.md) | | ☐ |
| 15 | A09 | What the app logged for tests 1 to 14 | [a09](../../notes/web/a09-logging-alerting-failures.md) | | ☐ |
| 16 | A10 | Malformed input, error behaviour, fail-open check | [a10](../../notes/web/a10-exceptional-conditions.md) | | ☐ |
| 17 | SSRF | URL-fetching feature, internal reach | a01 | | ☐ |

## Validation record (fill in at the end)

| Metric | Count |
| --- | --- |
| Raw scanner findings (non-informational) | |
| Confirmed by manual reproduction | |
| Reported as unconfirmed | |
| Rejected (false positive or informational) | |
| Found only by manual testing | |

## Outputs

`scans/web-*`, `evidence/web/`, `findings/VAPT-0xx-*.md`, retest results in the report.
