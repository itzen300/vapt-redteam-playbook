# Methodology

Standards followed: PTES (phases), OWASP WSTG (web test cases), OWASP MASTG (mobile), NIST SP 800-115 (technical testing structure), CVSS 3.1 (scoring), CWE (classification), MITRE ATT&CK (technique mapping).

## Phases

| # | Phase | Output | Notes file |
| --- | --- | --- | --- |
| 1 | Pre-engagement | Scope, RoE, targets, contacts | [00-scope-and-roe](00-scope-and-roe.md) |
| 2 | Recon (passive then active) | Hosts, subdomains, tech stack | [../cheatsheets/recon-and-scanning.md](../cheatsheets/recon-and-scanning.md) |
| 3 | Enumeration | Ports, services, endpoints, roles | same |
| 4 | Vulnerability analysis | Candidate issues (scanner plus manual) | [../notes/web](../notes/web/) |
| 5 | Manual validation | Confirmed, unconfirmed, rejected | below |
| 6 | Exploitation | Proof of impact with minimum impact | [../notes](../notes/) |
| 7 | Post-exploitation | Privilege and pivot paths, as allowed | [../notes/ad-redteam](../notes/ad-redteam/) |
| 8 | Reporting | Report, tracker, evidence | [02-reporting-guide](02-reporting-guide.md) |
| 9 | Retest | Resolved, partial, not resolved | [02-reporting-guide](02-reporting-guide.md) |

## Manual validation record

For every scanner result, record one of three outcomes and keep the reason.

| Outcome | Meaning | Action |
| --- | --- | --- |
| Confirmed | Reproduced by hand with evidence | Becomes a finding |
| Unconfirmed | Plausible but not reproduced | Listed as unconfirmed with reason |
| Rejected | False positive or informational | Listed with reason, not scored |

Report the counts: raw scanner findings, confirmed, unconfirmed, rejected, and findings found only by manual testing.

## Web test flow (WSTG-aligned)

1. Map the app: crawl, sitemap, JavaScript files, API calls, roles, objects and their IDs.
2. Authentication and session: lockout, reset flow, token strength, logout, fixation.
3. Authorisation: horizontal (user A to user B), vertical (user to admin), function-level.
4. Input handling: injection, XSS, file handling, XML, deserialisation.
5. Business logic: state, limits, sequencing, race conditions.
6. Configuration: headers, TLS, error handling, debug endpoints, storage buckets.
7. Client side: DOM XSS, postMessage, CORS, storage.

## Severity decisions

Score with CVSS 3.1, then adjust the priority (not the score) for business context: exposed to the internet, data sensitivity, exploit availability (EPSS, CISA KEV). Document the reasoning in the finding.
