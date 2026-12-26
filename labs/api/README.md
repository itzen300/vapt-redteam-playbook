# API Lab

## Target

**OWASP crAPI** (completely ridiculous API): a vulnerable REST application covering most of the OWASP API Top 10.

```bash
mkdir -p labs/api/crapi && cd labs/api/crapi
curl -sLO https://raw.githubusercontent.com/OWASP/crAPI/main/deploy/docker/docker-compose.yml
# Edit the file so published ports bind to 127.0.0.1 (for example "127.0.0.1:8888:80") before starting
docker compose pull
docker compose -f docker-compose.yml --compatibility up -d
```

Typical endpoints: web UI `http://127.0.0.1:8888`, mailbox `http://127.0.0.1:8025`. Check the crAPI README for the current ports. The downloaded compose file is third-party content, so `labs/api/crapi/` is not committed (add it to `.gitignore` if you keep it in the repo folder).

## Setup for testing

1. Register at least two users plus use the admin or mechanic flows.
2. Capture each user's token; configure Burp with Autorize and JWT Editor.
3. Build an endpoint table: method, path, parameters, role needed, object type.

## Test plan

| # | Risk | Test | Finding ID | Done |
| --- | --- | --- | --- | --- |
| 1 | API1 BOLA | Vehicle, mechanic report, order and community post IDs across users | | ☐ |
| 2 | API2 Broken Auth | Password reset and OTP brute force, token handling, JWT tampering | | ☐ |
| 3 | API3 Property level | Extra fields in profile and order calls, excessive data in responses | | ☐ |
| 4 | API4 Resource consumption | Large limits, no rate limiting on OTP and contact mechanic | | ☐ |
| 5 | API5 BFLA | Admin and mechanic functions as normal user, method switching | | ☐ |
| 6 | API6 Business flows | Coupon and credit abuse, repeat actions | | ☐ |
| 7 | API7 SSRF | Contact-mechanic or URL-fetch style features | | ☐ |
| 8 | API8 Misconfiguration | CORS, error messages, headers | | ☐ |
| 9 | API9 Inventory | Old versions, hidden routes, exposed docs | | ☐ |
| 10 | API10 Unsafe consumption | Trust in upstream data | | ☐ |
| 11 | Injection | SQL and NoSQL probes in search and filter fields | | ☐ |
| 12 | JWT | `alg:none`, weak secret, claim tampering | | ☐ |

Notes: [../../notes/api/api-top10-2023.md](../../notes/api/api-top10-2023.md), [../../notes/api/jwt-oauth-graphql.md](../../notes/api/jwt-oauth-graphql.md).

## Optional second target

A GraphQL practice app (for example DVGA, Damn Vulnerable GraphQL Application) for the GraphQL checks.

## Outputs

`evidence/api/`, `findings/`, saved Burp requests as `.txt` in `scans/api-*`.
