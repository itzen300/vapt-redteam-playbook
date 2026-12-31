# VAPT (WAPT) - Red Teaming Experience Playbook

![CI](https://github.com/YOUR-USERNAME/vapt-redteam-playbook/actions/workflows/ci.yml/badge.svg)
![Status](https://img.shields.io/badge/status-notes%20complete%20%7C%20labs%20in%20progress-orange)
![Scope](https://img.shields.io/badge/scope-WAPT%20%7C%20API%20%7C%20Cloud%20%7C%20Android%20%7C%20AD-blue)

Working notes, lab plans, templates and tooling for end-to-end offensive security testing: web, API, cloud, Android (plus iOS basics) and Active Directory. Theory is written as fast-recall notes. Practical evidence is added lab by lab as it is completed.

> **Authorised testing only.** Every practical in this repo runs against systems I built and own (intentionally vulnerable training apps in isolated lab networks). Nothing here is aimed at third-party or production systems. See [docs/03-lab-safety.md](docs/03-lab-safety.md).

## What is inside

| Folder | Contents |
| --- | --- |
| [`notes/`](notes/) | Theory as notes: OWASP Top 10:2025, OWASP API Top 10 (2023), cloud, Android and iOS, AD and red team, CWE Top 25 (2025), ATT&CK v20, NIST and compliance crosswalk |
| [`cheatsheets/`](cheatsheets/) | Nmap, Burp, enumeration and exploitation command references |
| [`labs/`](labs/) | Lab plans with `docker-compose` files, target lists, test checklists and a status board |
| [`templates/`](templates/) | Finding, report, lab-log and scope/RoE templates, plus the findings tracker CSV |
| [`findings/`](findings/), [`evidence/`](evidence/), [`scans/`](scans/), [`report/`](report/) | Filled in as labs are completed |
| [`scripts/`](scripts/) | CVSS 3.1 calculator, report builder, security-header checker (tested, stdlib plus `requests`) |
| [`nuclei-templates/`](nuclei-templates/) | Custom detection templates (draft until validated in the lab) |
| [`interview/`](interview/) | Scenario-style questions with short answers |

## Coverage map

| Domain | Standard followed | Notes | Lab | Practical evidence |
| --- | --- | --- | --- | --- |
| Web (WAPT) | OWASP Top 10:2025, WSTG, CWE Top 25 | [notes/web](notes/web/) | [labs/web](labs/web/) | ⏳ pending |
| API | OWASP API Top 10 2023 | [notes/api](notes/api/) | [labs/api](labs/api/) | ⏳ pending |
| Cloud (AWS focus) | CIS Benchmarks, shared responsibility | [notes/cloud](notes/cloud/) | [labs/cloud](labs/cloud/) | ⏳ pending |
| Android (and iOS basics) | OWASP Mobile Top 10 2024, MASVS, MASTG | [notes/mobile](notes/mobile/) | [labs/android](labs/android/) | ⏳ pending |
| Network, AD, red team | PTES, MITRE ATT&CK v20 | [notes/ad-redteam](notes/ad-redteam/) | [labs/ad](labs/ad/) | ⏳ pending |
| Frameworks crosswalk | CWE, ATT&CK, NIST SP 800-115, CSF 2.0, SP 800-53 | [notes/frameworks](notes/frameworks/) | n/a | n/a |

Status key: ✅ done, 🔄 in progress, ⏳ pending. The table is updated in the same commit as the evidence it links to.

## Method in one page

`Scope and RoE` → `Recon` → `Enumeration` → `Vulnerability analysis` → `Manual validation` → `Exploitation (minimum impact)` → `Post-exploitation (as allowed)` → `Report` → `Retest`

Rules this repo follows:

1. Scanner output is a lead, never a finding. Each finding is reproduced by hand and the scanner-versus-manual split is reported.
2. Every finding has a CVSS 3.1 vector, a CWE, an OWASP mapping, reproduction steps, evidence and fix code.
3. Retests are real: the fix is applied, the test is repeated and the result is recorded, including partial and failed fixes.
4. Limitations are stated in every report (what was not tested).

## Quick start

```bash
git clone https://github.com/YOUR-USERNAME/vapt-redteam-playbook.git
cd vapt-redteam-playbook
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest -q                                   # run the tool tests
python scripts/cvss31.py "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"
docker compose -f labs/web/docker-compose.yml up -d    # web lab, bound to localhost only
```

Typical loop for each finding:

```bash
# 1. Create findings/VAPT-NNN-slug.md from the template and register it in findings-tracker.csv
python scripts/new_finding.py --title "IDOR in /api/orders exposes other users' orders" \
  --area api --vector "CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N" --cwe 639 --owasp "A01:2025 / API1:2023"

# 2. Fill in reproduction steps and evidence, then rebuild the summary
python scripts/build_report.py findings-tracker.csv -o report/summary.md
```

## Author

**Tazil Khan**: Cyber Security Engineer, purple-team focus (VAPT, SOC, GRC) with cloud and DevSecOps skills.
Certifications: eJPT (INE), INE ICCA (Cloud), TryHackMe Jr. Penetration Tester, Oracle OCI, CCNA training (Cisco NetAcad).
[Portfolio](https://hackit.tazil03cyber.workers.dev) · [LinkedIn](https://linkedin.com/in/tazilkhan360cybersecurity)

## Legal and ethical statement

Techniques are documented for education and defence. Use them only on systems you own or have explicit written permission to test. Proof-of-concept payloads are kept minimal and non-destructive. Licensed under MIT (see [LICENSE](LICENSE)).
