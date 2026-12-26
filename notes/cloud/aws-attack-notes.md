# AWS Attack Notes

Lab account only. Commands are for enumeration and proof in your own environment.

## 1. Who am I

```bash
aws sts get-caller-identity
aws iam get-user
aws iam list-attached-user-policies --user-name <user>
aws iam list-user-policies --user-name <user>
aws iam list-groups-for-user --user-name <user>
```

## 2. Enumerate

```bash
aws s3 ls                                   # buckets
aws s3 ls s3://<bucket> --no-sign-request   # anonymous access test (own bucket)
aws ec2 describe-instances --query 'Reservations[].Instances[].[InstanceId,PublicIpAddress,IamInstanceProfile.Arn]'
aws ec2 describe-security-groups --query 'SecurityGroups[?IpPermissions[?IpRanges[?CidrIp==`0.0.0.0/0`]]].[GroupId,GroupName]'
aws lambda list-functions --query 'Functions[].[FunctionName,Role]'
aws secretsmanager list-secrets
aws ssm describe-parameters
aws iam list-roles --query 'Roles[].[RoleName,Arn]'
aws cloudtrail describe-trails
```

## 3. Common findings

| Finding | Test | Impact |
| --- | --- | --- |
| Public S3 bucket | Anonymous `ls` / `cp` | Data exposure |
| Wildcard IAM (`Action:*`, `Resource:*`) | Read policies | Full account takeover path |
| Long-lived access keys, keys in code | Gitleaks, repo scan | Credential theft |
| Security group open to `0.0.0.0/0` on 22, 3389, 3306 | `describe-security-groups` | Direct internet attack surface |
| IMDSv1 enabled | `curl http://169.254.169.254/latest/meta-data/` from instance | SSRF to role credentials |
| Public EBS or RDS snapshot | `describe-snapshots --restorable-by-user-ids all` | Data exposure |
| Unencrypted storage | Check S3, EBS, RDS settings | Compliance gap |
| No CloudTrail, no GuardDuty | `describe-trails`, `list-detectors` | Undetected activity |
| MFA missing on root and privileged users | Credential report | Account takeover |

## 4. Metadata service

```bash
# IMDSv1 (weak)
curl -s http://169.254.169.254/latest/meta-data/iam/security-credentials/
# IMDSv2 (needs token; SSRF usually cannot send the header)
TOKEN=$(curl -s -X PUT http://169.254.169.254/latest/api/token -H 'X-aws-ec2-metadata-token-ttl-seconds: 60')
curl -s -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data/
```

Fix: require IMDSv2 (`HttpTokens=required`), hop limit 1, least-privilege instance roles.

## 5. IAM privilege escalation patterns (know these names)

| Permission combination | Idea |
| --- | --- |
| `iam:CreatePolicyVersion` | Make a new default policy version with admin rights |
| `iam:SetDefaultPolicyVersion` | Switch to an older, more permissive version |
| `iam:AttachUserPolicy` / `AttachRolePolicy` | Attach `AdministratorAccess` |
| `iam:PutUserPolicy` / `PutRolePolicy` | Inline admin policy |
| `iam:CreateAccessKey` | Make keys for a privileged user |
| `iam:PassRole` + `ec2:RunInstances` | Launch an instance with a powerful role |
| `iam:PassRole` + `lambda:CreateFunction` + `lambda:InvokeFunction` | Run code as a powerful role |
| `iam:UpdateAssumeRolePolicy` | Let yourself assume a privileged role |
| `sts:AssumeRole` on over-trusting roles | Cross-account or cross-role pivot |

Automate discovery with Pacu (`run iam__privesc_scan`) and verify manually.

## 6. Posture scans

```bash
prowler aws --severity critical high                 # CIS-aligned checks
scout aws                                            # ScoutSuite HTML report
checkov -d terraform/                                # IaC scan before apply
```

## 7. Detection to check

CloudTrail enabled in all regions with log validation, GuardDuty on, alerts for root login, console login without MFA, IAM policy changes, access-key creation, security group changes.

## Azure and GCP quick map

| AWS | Azure | GCP |
| --- | --- | --- |
| IAM user and role | Entra ID user, managed identity | IAM principal, service account |
| S3 | Blob storage | Cloud Storage |
| Security group | NSG | VPC firewall rule |
| IMDS | IMDS (`169.254.169.254`, header `Metadata:true`) | Metadata server (`Metadata-Flavor: Google`) |
| CloudTrail | Activity log | Cloud Audit Logs |

## Lab evidence

- [ ] Account/lab: ______ | Finding IDs: ______ | Evidence: `evidence/cloud/`
