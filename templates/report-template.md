# Penetration Test Report: <Engagement name>

| Field | Value |
| --- | --- |
| Version | 1.0 |
| Date | YYYY-MM-DD |
| Tester | Tazil Khan |
| Environment | Own isolated lab (state targets and versions) |
| Classification | Public lab report |

## 1. Executive summary

- Overall risk: **<Critical/High/Medium/Low>** and why, in one sentence.
- Totals: Critical _, High _, Medium _, Low _.
- Top three issues in plain language.
- Headline recommendation.

## 2. Scope, approach and limitations

### 2.1 Scope

Targets, versions, network ranges, test window.

### 2.2 Methodology

PTES phases, OWASP WSTG / API / MASTG, NIST SP 800-115, CVSS 3.1, CWE, ATT&CK.

### 2.3 Tools

Only tools actually used.

### 2.4 Limitations

What was not tested and why.

## 3. Findings summary

Generated with `python scripts/build_report.py findings-tracker.csv -o report/summary.md` and pasted here.

### 3.1 Manual validation of automated findings

| Metric | Count |
| --- | --- |
| Raw scanner findings (non-informational) | |
| Confirmed by manual reproduction | |
| Reported as unconfirmed | |
| Rejected | |
| Found only by manual testing | |

Each rejected item with its reason.

## 4. Detailed findings

One section per finding using `templates/finding-template.md`.

## 5. Attack paths and chained impact

Diagram and narrative of how findings combine.

## 6. Remediation roadmap

| Priority | Action | Findings covered | Effort |
| --- | --- | --- | --- |
| 1 | | | |

## 7. Retest results

| Finding | Original | After retest | Notes |
| --- | --- | --- | --- |

## Appendix

A. Tool versions. B. Raw output index (`scans/`). C. CVSS vectors. D. Glossary.
