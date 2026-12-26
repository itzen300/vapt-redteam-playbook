# Labs

Each lab folder holds the target list, setup steps, a test plan mapped to the notes, and a log. Complete a lab, add findings and evidence, then flip the status here and in the root README.

| Lab | Targets | Notes it exercises | Test plan | Status |
| --- | --- | --- | --- | --- |
| [Web](web/) | OWASP Juice Shop, DVWA | OWASP Top 10:2025, CWE Top 25 | [web/README.md](web/README.md) | ⏳ not started |
| [API](api/) | OWASP crAPI | OWASP API Top 10 2023, JWT, GraphQL | [api/README.md](api/README.md) | ⏳ not started |
| [Cloud](cloud/) | Own AWS lab account, CloudGoat | AWS notes, misconfiguration checklist, IaC | [cloud/README.md](cloud/README.md) | ⏳ not started |
| [Android](android/) | InsecureBankv2, DIVA, MobSF | Mobile Top 10 2024, MASTG | [android/README.md](android/README.md) | ⏳ not started |
| [AD and network](ad/) | AD lab (GOAD or own build), Linux and Windows hosts | AD notes, privilege escalation | [ad/README.md](ad/README.md) | ⏳ not started |

## Order of work (suggested)

1. Web lab, because it produces the first report and most CWE Top 25 coverage.
2. API lab, using the same Burp setup.
3. AD and network lab, paired with detection work in the SOC lab.
4. Android, then cloud.

## Per-lab routine

1. Copy `templates/scope-roe-template.md` and fill it in.
2. Start the lab, snapshot, and record the date in a lab log (`templates/lab-log-template.md`).
3. Test per the lab plan; save raw output to `scans/` and proof to `evidence/<area>/`.
4. One file per finding in `findings/` and one row in `findings-tracker.csv`.
5. Run `python scripts/build_report.py findings-tracker.csv -o report/summary.md`.
6. Fix the issue in the lab, retest, record the result.
7. Update the status table and commit: `git commit -m "web: complete A01 testing, 4 findings"`.
