# Frameworks and Standards

Say what each one is for: risk lists rank flaws, testing guides say how to test, and NIST and ISO frame the programme.

| Framework | Type | Use it for | Note |
| --- | --- | --- | --- |
| OWASP Top 10:2025 | Web risk list | Mapping web findings | [../web](../web/) |
| OWASP API Top 10 2023 | API risk list | Mapping API findings | [../api](../api/) |
| OWASP Mobile Top 10 2024 | Mobile risk list | Mapping mobile findings | [../mobile](../mobile/) |
| OWASP WSTG, ASVS | Testing guide, verification standard | Test cases and coverage | [crosswalk](crosswalk.md) |
| OWASP MASVS, MASTG | Mobile standard and guide | Mobile test cases | [crosswalk](crosswalk.md) |
| CWE Top 25 (2025) | Weakness ranking (formerly SANS/CWE Top 25) | Root-cause tagging | [cwe-top25-2025.md](cwe-top25-2025.md) |
| MITRE ATT&CK v20 | Adversary behaviour knowledge base | Red team plans, detection mapping | [mitre-attack-v20.md](mitre-attack-v20.md) |
| NIST SP 800-115, CSF 2.0, SP 800-53 | Testing guide, programme framework, control catalogue | Method, maturity, control mapping | [nist-and-compliance.md](nist-and-compliance.md) |
| PTES, OSSTMM | Pentest methodologies | Engagement flow | [../../docs/01-methodology.md](../../docs/01-methodology.md) |
| CIS Benchmarks | Hardening baselines | Cloud and host configuration | [../cloud](../cloud/) |
| PCI DSS, ISO 27001, SOC 2, DPDP Act | Compliance | Why a client needs testing | [nist-and-compliance.md](nist-and-compliance.md) |

How to use in a report: every finding carries one **CWE** (root cause), one **OWASP category** (risk grouping), one **CVSS vector** (score), and where relevant one **ATT&CK technique** (behaviour).
