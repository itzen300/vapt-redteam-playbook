# Common Web Attacks: Quick Reference

One-page recall for attacks that cut across the Top 10 categories.

| Attack | Idea | Safe lab probe | Fix |
| --- | --- | --- | --- |
| CSRF | Browser sends an unintended state change | Remove or reuse the token; replay from another origin | Anti-CSRF token, `SameSite`, re-auth for sensitive actions |
| SSRF | Server fetches attacker URL | URL to your listener, then `http://127.0.0.1`, metadata IP | Allowlist, block private and link-local ranges, IMDSv2 |
| XXE | XML parser resolves entities | External entity reading a lab file | Disable DTD and external entities |
| SSTI | User input evaluated by template engine | `{{7*7}}`, `${7*7}`, `<%= 7*7 %>` | No user input in templates, sandbox |
| Path traversal / LFI | Escape intended directory | `../../etc/hostname`, double-encoded `%252e%252e%252f` | Canonicalise, allowlist, chroot |
| File upload | Dangerous file stored or executed | Change extension, MIME, magic bytes, double extension | Allowlist, rename, store outside web root, scan |
| Open redirect | Redirect to attacker URL | `?next=//example.org`, `?next=/\example.org` | Allowlist redirect targets |
| Clickjacking | Page framed by attacker | Load in iframe | `frame-ancestors`, `X-Frame-Options` |
| CORS misconfig | Cross-origin read with credentials | Reflect `Origin`, `null` origin | Strict allowlist, no credentials with wildcard |
| Host header attack | Trusting `Host` for links and routing | Change `Host` on reset request | Fixed server-side base URL |
| HTTP request smuggling | Front end and back end disagree on length | CL.TE / TE.CL probes (Burp extension) | Consistent parsing, HTTP/2 end to end |
| Race condition | Parallel requests beat a check | Single-packet attack, send group in parallel | Locks, idempotency, atomic updates |
| Cache poisoning / deception | Shared cache serves wrong content | Unkeyed headers, path confusion | Correct cache keys, `Cache-Control` |
| Prototype pollution | Writing `__proto__` on objects | `{"__proto__":{"x":1}}` | Safe merge, freeze prototypes |
| GraphQL abuse | Introspection, batching, depth | `{__schema{types{name}}}` | Disable introspection in prod, depth and cost limits |
| WebSocket issues | No origin or auth check | Cross-site WebSocket hijack | Verify `Origin`, token auth |

## SSRF target ladder (lab cloud only)

1. Own listener (proves server-side fetch)
2. `http://127.0.0.1:<port>` and internal hostnames (internal service reach)
3. `http://169.254.169.254/latest/meta-data/` (AWS metadata; IMDSv2 needs a token header, so blind SSRF often fails there)
4. Protocol tricks: `file://`, `gopher://`, DNS rebinding, redirects, decimal or IPv6 IP forms

## XSS filter bypass thinking

Change context, not just payload: attribute versus HTML versus JavaScript context, event handlers, encoding, `<svg>`, `<details ontoggle>`, template literals. Always confirm the sink and the encoding applied.
