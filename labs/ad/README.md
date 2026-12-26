# Active Directory and Network Lab

## Topology (isolated host-only network)

```text
Kali (attacker)  ──┐
                   ├── host-only 10.10.10.0/24
DC01 (Windows Server, AD DS, DNS)
WS01 (Windows 10/11, domain joined)
SRV01 (Windows Server or Linux, file share, vulnerable service)
LNX01 (Linux, privilege escalation practice)
```

Build options: your own build from evaluation ISOs, or a ready-made vulnerable AD project such as GOAD. Use isolated networking only.

## Test plan

| # | Stage | Task | ATT&CK | Detection written | Finding ID | Done |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Recon | Scan, enumerate SMB, LDAP, DNS | T1595, T1046 | | | ☐ |
| 2 | Foothold | LLMNR poisoning, capture and crack NetNTLMv2 | T1557.001 | | | ☐ |
| 3 | Relay | SMB signing check and relay | T1557.001 | | | ☐ |
| 4 | Enumerate | BloodHound collection, attack paths | T1087, T1069 | | | ☐ |
| 5 | Roast | Kerberoasting and AS-REP roasting | T1558.003, .004 | | | ☐ |
| 6 | Spray | Password spraying with lockout awareness | T1110.003 | | | ☐ |
| 7 | Lateral | Pass-the-hash, WinRM, SMB exec | T1550.002, T1021 | | | ☐ |
| 8 | Escalate | ACL abuse or ADCS template abuse | T1098, T1649 | | | ☐ |
| 9 | Dominance | DCSync | T1003.006 | | | ☐ |
| 10 | Linux privesc | Sudo, SUID, cron, capabilities on LNX01 | T1548 | | | ☐ |
| 11 | Windows privesc | Service paths, tokens, stored credentials | T1068, T1574 | | | ☐ |
| 12 | Exploitation | Unpatched service exploit with Metasploit | T1190 | | | ☐ |
| 13 | Report | Attack narrative with timeline and detection gaps | all | | | ☐ |

Notes: [../../notes/ad-redteam/](../../notes/ad-redteam/). Detection side: connect to your SIEM or SOC lab (Wazuh or Splunk) and write a rule per technique.

## Deliverable

An attack-path diagram, a technique table (tool, telemetry, rule, result), and one finding per exploited weakness with fixes: disable LLMNR, enforce SMB signing, strong service-account passwords or gMSA, restrict replication rights, fix ADCS templates.

## Outputs

`evidence/network/`, `scans/nmap/`, `findings/`, detection rules in a `detections/` folder when added.
