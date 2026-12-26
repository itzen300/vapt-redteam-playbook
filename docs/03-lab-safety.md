# Lab Safety

## Network isolation

- Run attacker and target VMs on a host-only or isolated NAT network. No bridged adapters for vulnerable machines.
- Containers bind to `127.0.0.1` only (the compose files in `labs/` already do this).
- Never expose DVWA, Juice Shop, crAPI or any vulnerable VM to the internet or the home LAN.
- Keep a separate browser profile for Burp traffic.

## Host hygiene

- Snapshot VMs before exploitation and revert after.
- Do not run unknown exploit code without reading it first.
- Keep malware-like tooling in the VM, not on the host.

## Cloud lab

- Use a dedicated AWS account with a billing alarm (for example USD 5).
- Create resources only through Terraform so `terraform destroy` removes everything.
- Never commit access keys. `.gitignore` blocks common key files, and `gitleaks` should be run before every push:

```bash
gitleaks detect --source . --no-banner
```

## Data handling

- Use only synthetic data. Real credentials, tokens and personal data never enter this repo.
- Redact hostnames, IPs and tokens that identify real environments (including any employer or client environment).
