# Custom Nuclei Templates

**Status: draft.** Validate each template and run it against your lab before relying on it, then move it to "tested" below.

```bash
nuclei -validate -t nuclei-templates/
nuclei -u http://127.0.0.1:3000 -t nuclei-templates/ -debug
```

| Template | Detects | Severity | Status |
| --- | --- | --- | --- |
| [exposed-env-file.yaml](exposed-env-file.yaml) | Readable `.env` file with secret-like keys | High | draft |
| [exposed-git-config.yaml](exposed-git-config.yaml) | Exposed `.git/config` | Medium | draft |
| [graphql-introspection-enabled.yaml](graphql-introspection-enabled.yaml) | GraphQL introspection on `/graphql` | Low | draft |
| [swagger-ui-exposed.yaml](swagger-ui-exposed.yaml) | Public Swagger or OpenAPI documentation | Info | draft |

Rules: low false-positive matchers (status plus content check), no destructive requests, authorised targets only. When a template works in the lab, consider contributing it upstream to the public nuclei-templates project.
