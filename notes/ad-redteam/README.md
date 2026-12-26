# Network, Active Directory and Red Team Notes

| File | Topic |
| --- | --- |
| [active-directory.md](active-directory.md) | AD structure, Kerberos, enumeration, attack paths and defences |
| [privilege-escalation.md](privilege-escalation.md) | Linux and Windows local privilege escalation checklists |
| [red-team-ops.md](red-team-ops.md) | Kill chain, ATT&CK mapping, OPSEC, purple-team loop |

Everything here is practised only in the isolated lab in [`labs/ad`](../../labs/ad/). The goal is to understand each technique, run it with existing tools, and write the matching detection.

## Pentest versus red team

| | Penetration test | Red team |
| --- | --- | --- |
| Goal | Find as many vulnerabilities as possible in scope | Reach an objective (for example domain admin, data access) |
| Noise | Not a concern | Stealth is part of the test |
| Tests | Technical controls | People, process, technology and detection |
| Duration | Days to weeks | Weeks to months |
| Output | Findings list | Attack narrative and detection gaps |
