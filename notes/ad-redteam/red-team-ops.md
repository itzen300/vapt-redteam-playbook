# Red Team Operations Notes

Conceptual and lab-oriented. Uses existing, public tooling in an isolated lab. No custom malware.

## Kill chain mapped to ATT&CK tactics (v20, 15 Enterprise tactics)

| Phase | Tactic | Example techniques |
| --- | --- | --- |
| Plan | Reconnaissance (TA0043) | T1595 Active Scanning, T1593 Search Open Websites, T1589 Gather Victim Identity Info |
| Prepare | Resource Development (TA0042) | T1583 Acquire Infrastructure, T1587 Develop Capabilities |
| Get in | Initial Access (TA0001) | T1566 Phishing, T1190 Exploit Public-Facing App, T1078 Valid Accounts |
| Run | Execution (TA0002) | T1059 Command and Scripting Interpreter, T1204 User Execution |
| Stay | Persistence (TA0003) | T1136 Create Account, T1053 Scheduled Task, T1547 Boot or Logon Autostart |
| Rise | Privilege Escalation (TA0004) | T1068 Exploit for Priv Esc, T1548 Abuse Elevation Control |
| Hide | Stealth (TA0005), Defense Impairment (TA0112) | v19 split of Defense Evasion; check v20 IDs before mapping |
| Steal | Credential Access (TA0006) | T1003 OS Credential Dumping, T1558 Kerberos Tickets, T1110 Brute Force |
| Look | Discovery (TA0007) | T1087 Account, T1018 Remote System, T1046 Network Service |
| Move | Lateral Movement (TA0008) | T1021 Remote Services, T1550 Alternate Auth Material |
| Gather | Collection (TA0009) | T1005 Local Data, T1114 Email |
| Control | Command and Control (TA0011) | T1071 Application Layer Protocol, T1572 Protocol Tunneling |
| Leave with data | Exfiltration (TA0010) | T1041 Exfiltration Over C2, T1567 Over Web Service |
| Cause harm | Impact (TA0040) | T1486 Data Encrypted for Impact (tabletop only) |

Note: the old "Impair Defenses" technique mapping changed with v19/v20; verify current IDs on attack.mitre.org before putting a technique ID in a report.

## Operation phases (lab exercise)

1. **Objective and rules:** pick one (for example "read a flag from the file server as a domain admin"), write allowed techniques and stop conditions.
2. **Initial access (lab):** simulated phishing against a lab mailbox, or exposed vulnerable service.
3. **Foothold:** low-privilege shell, enumerate host and domain.
4. **Escalate and move:** credential access and lateral movement along the AD path from [active-directory.md](active-directory.md).
5. **Objective:** capture the flag or sensitive lab file.
6. **Cleanup and debrief:** remove artifacts, timeline of actions with timestamps for the blue team.

## C2 concepts (use an existing framework in the lab, for example Sliver or Havoc)

| Concept | Notes |
| --- | --- |
| Listener, implant, beacon | Callback pattern, sleep and jitter |
| Redirector | Hides the real team server behind a relay |
| Malleable traffic profile | Blends beacon traffic with normal HTTP |
| Staged versus stageless | Size and detection trade-offs |
| OPSEC | Avoid unneeded commands, noisy tools, shared infrastructure reuse |

## Purple-team loop (ties to the SOC lab)

1. Pick an ATT&CK technique.
2. Run it in the lab with a known tool.
3. Check what the SIEM and EDR logged and alerted.
4. Write or tune the detection (Sigma or Wazuh rule).
5. Re-run and record before and after.

| Technique | Run with | Telemetry expected | Rule written | Result |
| --- | --- | --- | --- | --- |
| T1558.003 Kerberoasting | `GetUserSPNs.py` | 4769, RC4 | ______ | ⏳ |
| T1003.006 DCSync | `secretsdump.py` | 4662 | ______ | ⏳ |
| T1110.003 Password Spraying | NetExec | 4625 bursts | ______ | ⏳ |
| T1557.001 LLMNR Poisoning | Responder | LLMNR/NBT-NS traffic | ______ | ⏳ |

## Social engineering notes (awareness)

Phishing, spear phishing, vishing, smishing, pretexting, tailgating. Defences: phishing-resistant MFA, SPF, DKIM, DMARC, awareness training, reporting button. Only run simulations with written permission.

## Lab evidence

- [ ] Operation objective: ______ | Timeline: `report/` | Detections: ______
