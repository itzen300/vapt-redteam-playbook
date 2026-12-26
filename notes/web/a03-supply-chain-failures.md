# A03:2025 Software Supply Chain Failures

**One line:** compromise or weakness anywhere in dependencies, build systems or distribution. It widens the old "Vulnerable and Outdated Components" to the whole supply chain.

| Field | Value |
| --- | --- |
| CWE | 1395 Dependency on Vulnerable Third-Party Component, 1104, 829 Inclusion from Untrusted Control Sphere |
| ATT&CK | T1195 Supply Chain Compromise, T1190 |
| Typical CVSS | Inherits the CVE of the component |

## Variants

- Known-vulnerable libraries, frameworks, plugins, container base images
- Typosquatted or hijacked packages, dependency confusion (internal name published publicly)
- Compromised CI/CD (exposed Jenkins, secrets in logs, unprotected pipelines)
- Unpinned versions, no lockfiles, no integrity hashes
- Third-party scripts loaded without Subresource Integrity (SRI)
- Unsigned build artifacts and update channels

## Test steps

1. Fingerprint component versions (headers, JS files, `package.json`, error pages).
2. Match versions to CVEs; confirm exploitability before reporting, since presence alone is not impact.
3. Review `package-lock.json`, `requirements.txt`, Dockerfile base images.
4. Look for exposed CI/CD (`/jenkins`, `/.github`, `.gitlab-ci.yml`) and secrets in repositories.
5. Check external `<script src>` for SRI and for third-party hosts.

## PoC patterns

```bash
npm audit --omit=dev
pip install pip-audit && pip-audit -r requirements.txt
trivy image --severity HIGH,CRITICAL app:latest
trivy fs --scanners vuln,secret .
gitleaks detect --source . --no-banner
syft . -o cyclonedx-json > sbom.json && grype sbom:sbom.json
```

## Tools

Trivy, Grype, Syft (SBOM), OWASP Dependency-Check, `npm audit`, `pip-audit`, Retire.js, Gitleaks, Semgrep supply-chain rules.

## Fix

Maintain an SBOM, pin and verify dependencies, automated SCA in CI, private registry with scoped namespaces, minimal base images, signed artifacts, least-privilege pipelines, SRI for third-party scripts.

## Interview one-liners

- Dependency confusion: a build pulls a public package that shares an internal package's name.
- A scanner hit is a lead: check whether the vulnerable function is reachable.

## Lab evidence

- [ ] Target: ______ | Finding ID: ______ | Evidence: `evidence/web/`
