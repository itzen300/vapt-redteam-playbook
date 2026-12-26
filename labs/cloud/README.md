# Cloud Lab (AWS)

## Rules

- Dedicated AWS account, billing alarm set, one region, no long-running instances.
- Create resources with Terraform or CloudGoat so teardown is one command.
- Never commit keys or Terraform state (`.gitignore` covers `*.key` and `.env`; add `*.tfstate*`).

## Targets

| Option | Purpose |
| --- | --- |
| CloudGoat scenarios | Vulnerable-by-design AWS scenarios deployed into your own account |
| Own Terraform stack | Build a small app (EC2, S3, IAM role), introduce misconfigurations deliberately, scan, then fix |
| Local emulation (LocalStack) | Free practice for S3 and IAM commands before touching real AWS |

## Plan

| # | Task | Tool | Finding ID | Done |
| --- | --- | --- | --- | --- |
| 1 | Baseline posture scan of the account | Prowler, ScoutSuite | | ☐ |
| 2 | Public bucket discovery and anonymous access test | `aws s3`, `--no-sign-request` | | ☐ |
| 3 | Over-permissive IAM and privilege escalation path | Pacu, manual policy review | | ☐ |
| 4 | Metadata service via SSRF to role credentials (IMDSv1 versus v2) | Web lab SSRF plus EC2 | | ☐ |
| 5 | Security group exposure | `describe-security-groups` | | ☐ |
| 6 | Secrets in Lambda environment, user data, repos | `aws lambda`, Gitleaks | | ☐ |
| 7 | Logging and detection check | CloudTrail, GuardDuty | | ☐ |
| 8 | IaC scan of own Terraform before apply | Checkov, tfsec | | ☐ |
| 9 | Fix every finding in Terraform and re-scan | Terraform, Prowler | | ☐ |

## Attack path write-up template

`Initial access` → `Credential or role obtained` → `Enumeration` → `Escalation` → `Impact` → `Detection gap` → `Fix`. Draw it as a diagram and place it in the report.

Notes: [../../notes/cloud/](../../notes/cloud/).

## Outputs

`scans/cloud-prowler-*.json`, `evidence/cloud/`, `findings/`, Terraform fixes in a `terraform/` folder when added.
