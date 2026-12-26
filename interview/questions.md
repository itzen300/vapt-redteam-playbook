# Interview Question Bank (Fresher to L1 Offensive)

Answer aloud in under 90 seconds, then compare with the short answer. Use real lab findings from this repo as your examples once they exist.

## Fundamentals

| Question | Short answer |
| --- | --- |
| VA versus PT | Assessment finds and lists weaknesses; a pentest exploits them to prove impact |
| Black, grey, white box | No information, partial access or documents, full source and configuration |
| Pentest versus red team | Pentest maximises findings in scope; red team pursues an objective and tests detection |
| What happens when you open a URL | DNS, TCP/QUIC, TLS, HTTP request, server work, response, render; name an attack at each step |
| 401 versus 403 | Not authenticated versus authenticated but refused |
| Hash versus encryption versus encoding | One-way integrity, reversible with key, reversible without key |
| TCP three-way handshake | SYN, SYN-ACK, ACK |
| Open, closed, filtered port | Listening, reachable but not listening, blocked or no reply |

## Web

| Question | Short answer |
| --- | --- |
| IDOR when IDs are UUIDs | Use two accounts, swap IDs, find leaked UUIDs; random is not authorised |
| Stored versus reflected versus DOM XSS | Saved and served, echoed in the response, client-side sink |
| XSS but cookies are HttpOnly | Script still acts as the user; cookie theft is only one impact |
| CSRF versus SSRF | Browser abuse versus server-network abuse |
| Confirm blind SQLi | Boolean differences, then controlled time delay, repeat to rule out latency |
| Why parameterised queries | Separates code from data so input cannot change query structure |
| What changed in OWASP Top 10:2025 | Supply chain failures and exceptional conditions are new; SSRF merged into access control; misconfiguration moved to #2 |
| Race condition example | Parallel redemption of a single-use coupon |
| Scanner says Critical | Validate by hand, check backported fixes, assess real impact, then report |

## API, cloud, mobile

| Question | Short answer |
| --- | --- |
| BOLA versus BFLA | Object-level (wrong object) versus function-level (wrong action or role) |
| JWT attacks | `alg:none`, weak secret, algorithm confusion, claim tamper, no expiry check |
| Mass assignment | Client sets fields the server binds without an allowlist |
| IMDSv1 versus IMDSv2 | Simple GET versus session token header; v2 resists most SSRF |
| Public S3 bucket impact | Anonymous list or read of data; check Block Public Access |
| Cloud privesc via IAM | `iam:PassRole` with compute service, `CreatePolicyVersion`, `AttachUserPolicy` |
| Android MITM on Android 7+ | Apps ignore user CAs; use rooted lab device with system CA or Frida pinning bypass |
| Exported component risk | Other apps can call it; test intents and permissions |
| Insecure storage on Android | SharedPreferences, SQLite, external storage, backups, logs |

## Network and AD

| Question | Short answer |
| --- | --- |
| Kerberoasting | Any domain user requests TGS for SPN accounts; ticket cracked offline |
| AS-REP roasting | Accounts without pre-authentication leak crackable AS-REP |
| LLMNR poisoning | Respond to name-resolution broadcasts, capture NetNTLM hashes |
| Pass-the-hash | Authenticate with the NTLM hash, no cracking needed |
| DCSync | Abuse replication rights to pull hashes; needs specific AD permissions |
| Linux privesc first checks | `sudo -l`, SUID, capabilities, cron, writable files, groups |
| Windows privesc first checks | `whoami /priv`, services and paths, scheduled tasks, stored credentials |
| Reverse versus bind shell | Target connects out versus target listens |

## Scenario questions

1. **You crash a production service during testing.** Stop, contact the agreed person, record time and actions, help restore, follow the rules of engagement.
2. **A client disputes your severity.** Show the CVSS vector metric by metric, the reproduction and a realistic attacker path; adjust only if a metric was wrong.
3. **You find real customer data.** Stop extracting, record minimal proof, report immediately through the agreed channel, do not keep copies.
4. **The scope lists one host, you find a neighbour.** Do not test it; note it and ask for a scope change.
5. **Walk me through your best finding.** Scope, approach, exploit chain, impact, fix, retest result (use a repo finding).

## Reporting

| Question | Short answer |
| --- | --- |
| Parts of a good finding | Title, severity, description, reproduction, evidence, impact, remediation, references |
| How do you score CVSS | Base metrics from the exploit conditions; justify each metric |
| Executive summary content | Overall risk, counts by severity, top issues, in business language |
| What is in a retest | Each finding re-tested with status: resolved, partial, not resolved, mitigated only |
