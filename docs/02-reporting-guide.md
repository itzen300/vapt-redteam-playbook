# Reporting Guide

A finding counts when someone else can reproduce it and fix it.

## Report structure

1. Executive summary: overall risk, severity counts, top three issues, in plain language
2. Scope, methodology and limitations
3. Findings summary table (ID, title, CVSS, status)
4. Manual validation summary (scanner versus manual)
5. Detailed findings (one per [finding template](../templates/finding-template.md))
6. Retest results
7. Appendices: tools, raw scan references, CVSS vectors

## Writing a good finding

| Part | Rule |
| --- | --- |
| Title | `<Flaw> in <component> allows <impact>` |
| Description | What it is and the root cause, two to four sentences |
| Reproduction | Numbered steps, exact requests and responses, a stranger can follow them |
| Evidence | Annotated screenshot or raw request and response, secrets masked |
| Impact | What an attacker gains, in business terms |
| Remediation | Specific code or configuration change, not "validate input" |
| References | CWE, OWASP category, vendor advice |

## CVSS 3.1 base metrics

`AV` attack vector, `AC` complexity, `PR` privileges required, `UI` user interaction, `S` scope, `C` `I` `A` impact.

| Score | Rating |
| --- | --- |
| 9.0 to 10.0 | Critical |
| 7.0 to 8.9 | High |
| 4.0 to 6.9 | Medium |
| 0.1 to 3.9 | Low |
| 0.0 | None |

Compute scores with the bundled tool: `python scripts/cvss31.py "CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N"` returns 6.1 Medium.

Common vectors: reflected XSS `AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N` (6.1), unauthenticated SQLi with full data access `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H` (9.8), IDOR reading others' data `AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N` (6.5).

## Retest statuses

| Status | Meaning |
| --- | --- |
| Resolved | Original attack fails, root cause fixed |
| Partially resolved | Attack harder or limited, root cause remains |
| Not resolved | Attack still works |
| Mitigated only | Blocked at another layer (for example firewall) while the flaw remains |

## Hygiene

- Mask tokens, cookies, passwords and personal data in screenshots.
- Keep raw scan output in `scans/` and reference it, do not paste it into the report.
- State limitations: targets not tested, time box, tools not used.
