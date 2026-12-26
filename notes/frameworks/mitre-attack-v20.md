# MITRE ATT&CK (v20)

ATT&CK v20 was released on October 13, 2026 and covers Enterprise (15 tactics), Mobile (12) and ICS (12). Check [attack.mitre.org/resources/updates](https://attack.mitre.org/resources/updates/) for newer versions. Major releases arrive each April and October.

**v19 change to remember:** Defense Evasion was split into **Stealth (TA0005)** and **Defense Impairment (TA0112)**, so Enterprise now has 15 tactics. Older reports and mappings that show 14 tactics, or the old "Impair Defenses" technique, need updating.

## Enterprise tactics (matrix order)

| # | Tactic | ID |
| --- | --- | --- |
| 1 | Reconnaissance | TA0043 |
| 2 | Resource Development | TA0042 |
| 3 | Initial Access | TA0001 |
| 4 | Execution | TA0002 |
| 5 | Persistence | TA0003 |
| 6 | Privilege Escalation | TA0004 |
| 7 | Stealth | TA0005 |
| 8 | Defense Impairment | TA0112 |
| 9 | Credential Access | TA0006 |
| 10 | Discovery | TA0007 |
| 11 | Lateral Movement | TA0008 |
| 12 | Collection | TA0009 |
| 13 | Command and Control | TA0011 |
| 14 | Exfiltration | TA0010 |
| 15 | Impact | TA0040 |

Terms: **tactic** = goal, **technique** = how, **sub-technique** = specific variant, **procedure** = a real implementation.

## Techniques used most in this repo

| ID | Technique | Where it appears |
| --- | --- | --- |
| T1595 | Active Scanning | Recon |
| T1190 | Exploit Public-Facing Application | Web and API findings |
| T1078 | Valid Accounts | Weak or default credentials, token theft |
| T1110 | Brute Force (.003 Spraying, .004 Stuffing) | A07, AD |
| T1059 | Command and Scripting Interpreter | Command injection, RCE |
| T1068 / T1548 | Privilege escalation techniques | Privesc notes |
| T1552 (.005 cloud metadata) | Unsecured Credentials | Cloud, hardcoded secrets |
| T1530 | Data from Cloud Storage | Public buckets |
| T1557.001 | LLMNR/NBT-NS Poisoning and SMB Relay | AD |
| T1558.003 / .004 | Kerberoasting / AS-REP Roasting | AD |
| T1003.006 | DCSync | AD |
| T1550.002 | Pass the Hash | AD |
| T1021 | Remote Services | Lateral movement |
| T1195 | Supply Chain Compromise | A03 |

## How to use ATT&CK in a pentest report

1. Map each finding's exploitation step to a technique ID (one line, not a section).
2. In red-team and purple-team write-ups, add a table: technique, tool, telemetry expected, detection written.
3. Use ATT&CK Navigator to colour covered techniques and show coverage gaps.
4. Mobile has its own matrix; cloud techniques live in Enterprise.
