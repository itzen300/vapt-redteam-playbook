# Containers, Kubernetes and IaC

## Docker checks

| Check | Command | Risk if wrong |
| --- | --- | --- |
| Running as root | `docker inspect -f '{{.Config.User}}' <c>` | Easier breakout and privilege abuse |
| Privileged mode | `docker inspect -f '{{.HostConfig.Privileged}}' <c>` | Near host-level access |
| Docker socket mounted | `docker inspect <c> \| grep docker.sock` | Container controls the host |
| Secrets in image layers | `docker history --no-trunc <img>`, Trivy secret scan | Credential leakage |
| Vulnerable base image | `trivy image <img>` | Known CVEs |
| Exposed ports | `docker ps --format '{{.Names}} {{.Ports}}'` | Attack surface |
| Capabilities | `docker inspect -f '{{.HostConfig.CapAdd}}' <c>` | Excess privilege |

Hardening: non-root user, read-only filesystem, drop capabilities, pinned and minimal base images, no secrets in build args, scan in CI.

## Kubernetes checks

| Area | Check |
| --- | --- |
| API server | Anonymous auth off, RBAC on, no public API endpoint |
| RBAC | No `cluster-admin` for workloads; `kubectl auth can-i --list` |
| Pods | No privileged, `hostPath`, `hostNetwork`; Pod Security Standards enforced |
| Secrets | Not in plain env vars or ConfigMaps; encryption at rest |
| Network | NetworkPolicies default deny |
| Service accounts | Token automount disabled unless needed |
| Supply chain | Image signing and admission control |

```bash
kubectl auth can-i --list
kubectl get pods -A -o jsonpath='{range .items[*]}{.metadata.name}{" "}{.spec.containers[*].securityContext.privileged}{"\n"}{end}'
kube-bench run                       # CIS Kubernetes benchmark
trivy k8s --report summary cluster
```

## Terraform and IaC

```bash
checkov -d .                         # misconfiguration scan of Terraform
tfsec .                              # alternative scanner
terraform plan -out tf.plan && terraform show -json tf.plan > plan.json
```

Typical IaC findings: public buckets, `0.0.0.0/0` ingress, unencrypted volumes, wildcard IAM, hardcoded secrets in `.tf` or state files (state files are sensitive; keep them out of Git).

## CI/CD security pipeline stages (DevSecOps)

| Stage | Tool | Catches |
| --- | --- | --- |
| Secrets | Gitleaks | Keys and tokens in commits |
| SAST | Semgrep | Insecure code patterns |
| SCA | Trivy, Grype, `pip-audit` | Vulnerable dependencies |
| IaC | Checkov, tfsec | Cloud misconfigurations |
| Image | Trivy | OS and package CVEs |
| DAST | OWASP ZAP baseline | Runtime web issues |

## Lab evidence

- [ ] Cluster or compose lab: ______ | Finding IDs: ______ | Evidence: `evidence/cloud/`
