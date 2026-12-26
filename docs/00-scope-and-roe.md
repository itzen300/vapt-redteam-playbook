# Scope and Rules of Engagement (master)

Use this as the standing scope for the whole repo. Per-engagement scopes use [`templates/scope-roe-template.md`](../templates/scope-roe-template.md).

## Standing scope

| Item | Value |
| --- | --- |
| Owner and tester | Tazil Khan (same person; stated openly in every report) |
| Environment | Isolated lab: VMs and containers on host-only or NAT networks |
| In scope | Own VMs, intentionally vulnerable apps (Juice Shop, DVWA, crAPI, InsecureBankv2, DIVA), own AWS lab account |
| Out of scope | Any host not listed in a lab file, internet targets, college or employer networks, other people's accounts |
| Allowed | Scanning, exploitation, credential attacks, post-exploitation on lab hosts |
| Forbidden | DoS against shared infrastructure, touching real user data, testing from the lab toward the home LAN |
| Cloud limits | Budget alarm on, one region, tear down with `terraform destroy` after each session |

## Rules of engagement checklist

- [ ] Target list written down before the first scan
- [ ] Lab network isolated (host-only or NAT with no route to the home LAN)
- [ ] Snapshots taken before exploitation
- [ ] Time window and stop conditions noted
- [ ] Evidence folder created for the session
- [ ] Secrets and tokens redacted before committing

## Why this matters

Real engagements need a signed statement of work, a rules-of-engagement document and a named client contact. This repo mirrors that discipline so a reviewer sees the same habits on lab work.
