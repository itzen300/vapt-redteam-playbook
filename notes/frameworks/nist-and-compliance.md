# NIST and Compliance Crosswalk

## NIST

| Document | What it is | Use in testing work |
| --- | --- | --- |
| SP 800-115 | Technical Guide to Information Security Testing and Assessment (2008) | Planning, discovery, attack and reporting phases; check csrc.nist.gov for any newer revision |
| [CSF 2.0](https://www.nist.gov/cyberframework/cybersecurity-framework) | Six functions: Govern, Identify, Protect, Detect, Respond, Recover | Map report recommendations to programme maturity |
| [SP 800-53 Rev 5 (Release 5.2.0)](https://csrc.nist.gov/News/2025/nist-releases-revision-to-sp-800-53-controls) | Security and privacy control catalogue | Map findings to control families (AC, IA, SC, SI, AU, CM) |
| SP 800-63 | Digital identity guidelines | Password and authentication requirements |
| SP 800-61 | Incident handling | Purple-team response exercises |

## Compliance drivers (why clients ask for testing)

| Standard | Testing link |
| --- | --- |
| PCI DSS v4.x | Requirement 11 covers vulnerability scans and penetration testing of the cardholder data environment |
| ISO 27001:2022 | Annex A 8.8 management of technical vulnerabilities, 8.29 security testing in development |
| SOC 2 | Evidence of vulnerability management and periodic testing under Common Criteria |
| HIPAA Security Rule | Risk analysis and technical safeguards; testing supports evaluation |
| GDPR | Article 32: regular testing of the effectiveness of security measures |
| India DPDP Act | Reasonable security safeguards for personal data; breach reporting duties |
| CERT-In directions | Incident reporting and security audit expectations for Indian entities |
| RBI / NPCI guidelines | Periodic VAPT for regulated financial entities |

Check the current text of each standard before quoting a clause number to a client.

## Finding-to-control mapping example

| Finding | CWE | OWASP | NIST SP 800-53 family | ISO 27001:2022 |
| --- | --- | --- | --- | --- |
| IDOR on orders API | 639 | A01, API1 | AC (Access Control) | 8.3 Information access restriction |
| No lockout on login | 307 | A07 | AC, IA | 8.5 Secure authentication |
| Missing logging of failed logins | 778 | A09 | AU (Audit) | 8.15 Logging |
| Public S3 bucket | 732 | A02 | AC, SC | 8.3, 8.20 |
| Outdated library with CVE | 1395 | A03 | SI, RA | 8.8 |

## PTES and OSSTMM in one line each

- **PTES:** seven phases from pre-engagement to reporting; the usual narrative for pentest engagements.
- **OSSTMM:** measurable operational security testing across channels (human, physical, wireless, telecom, data networks).
