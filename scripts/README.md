# Scripts

Small, tested tools that support the engagement workflow. Python 3.10+; only `security_headers.py` needs `requests`.

| Script | Purpose | Example |
| --- | --- | --- |
| `cvss31.py` | CVSS 3.1 base score calculator | `python scripts/cvss31.py "CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N"` |
| `new_finding.py` | Create `findings/VAPT-NNN-*.md` from the template and add a tracker row | `python scripts/new_finding.py --title "..." --area web --vector "..." --cwe 79` |
| `build_report.py` | Summarise the tracker into Markdown (counts by severity, area, method, retest) | `python scripts/build_report.py findings-tracker.csv -o report/summary.md` |
| `security_headers.py` | Check URLs for missing security headers and disclosure headers (authorised targets only) | `python scripts/security_headers.py urls.txt -o headers.csv` |

Run the tests with `pytest -q` from the repository root. CI runs them on every push.

Design notes: scores are always computed from the CVSS vector (the tracker never stores a number that can drift), invalid vectors fail loudly with exit code 2, and the scripts read and write plain files so they work in a Kali VM without extra setup.
