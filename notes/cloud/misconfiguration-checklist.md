# Cloud Misconfiguration Checklist

Tick as each item is tested in the lab. Severity is a starting point; score each real finding with CVSS.

| # | Area | Check | AWS test | Typical severity |
| --- | --- | --- | --- | --- |
| 1 | Identity | Root account has MFA and no access keys | Credential report | Critical |
| 2 | Identity | No wildcard admin policies for non-admins | `aws iam get-account-authorization-details` | High |
| 3 | Identity | Access keys rotated, none in code | Gitleaks, `list-access-keys` | High |
| 4 | Identity | MFA on all console users | Credential report | Medium |
| 5 | Storage | No public buckets or ACLs; Block Public Access on | `get-public-access-block` | High |
| 6 | Storage | Encryption at rest enabled (S3, EBS, RDS) | Service settings | Medium |
| 7 | Storage | Versioning and access logging on critical buckets | `get-bucket-versioning` | Low |
| 8 | Network | No `0.0.0.0/0` on admin and database ports | `describe-security-groups` | High |
| 9 | Network | Databases not publicly accessible | `describe-db-instances` | High |
| 10 | Compute | IMDSv2 required | `describe-instances` metadata options | High |
| 11 | Compute | Instance roles least privilege | Review attached policies | High |
| 12 | Secrets | Secrets in Secrets Manager or SSM, not environment variables | `lambda get-function-configuration` | Medium |
| 13 | Logging | CloudTrail multi-region on, log validation enabled | `describe-trails` | Medium |
| 14 | Logging | GuardDuty and Config enabled | `guardduty list-detectors` | Medium |
| 15 | Snapshots | No public EBS or RDS snapshots | `describe-snapshots` | High |
| 16 | Serverless | Function URLs authenticated, roles minimal | `lambda list-function-url-configs` | Medium |
| 17 | Containers | No privileged containers, images scanned, no secrets in layers | Trivy | High |
| 18 | IaC | Terraform scanned before apply | Checkov | Medium |

## Mapping to compliance (for reports)

CIS AWS Foundations Benchmark controls map to most rows. ISO 27001:2022 Annex A 8.8 (technical vulnerabilities), 8.15 (logging), 8.24 (cryptography) and PCI DSS requirements for logging and configuration standards are common client references.

## Lab evidence

- [ ] Prowler run ID: ______ | Report: `scans/` | Findings: ______
