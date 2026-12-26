# Cloud Security Notes (AWS focus)

| File | Topic |
| --- | --- |
| [aws-attack-notes.md](aws-attack-notes.md) | IAM, S3, metadata service, privilege escalation paths, logging, with enumeration commands |
| [misconfiguration-checklist.md](misconfiguration-checklist.md) | Provider-neutral checklist with AWS, Azure and GCP equivalents |
| [containers-and-iac.md](containers-and-iac.md) | Docker, Kubernetes and Terraform security checks |

## Shared responsibility in one table

| Layer | Provider | Customer |
| --- | --- | --- |
| Physical, hypervisor, managed service internals | ✅ | |
| Identity and access, data, network rules, OS patching on VMs, application | | ✅ |
| Logging enablement and monitoring | | ✅ |

## Cloud testing rules

1. Test only your own lab account and follow the provider's penetration testing policy.
2. Use least-privilege lab users; test escalation from a low-privilege identity.
3. Everything created by Terraform so `terraform destroy` cleans up.
4. Billing alarm on, one region, no long-running instances.

Tools: Prowler, ScoutSuite, Pacu, CloudGoat (vulnerable-by-design scenarios), Trivy, Checkov, `aws` CLI, `awscli-local` for offline practice.
