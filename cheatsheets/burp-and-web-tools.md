# Burp Suite and Web Tooling Cheatsheet

## Burp workflow

1. Set **Target scope** first; enable "Drop out-of-scope requests".
2. Browse the application through **Proxy** with a dedicated browser profile; install the Burp CA.
3. Review **Site map** and **HTTP history**; note parameters, roles, IDs and tokens.
4. **Repeater:** manual tests. **Intruder** (or Turbo Intruder): fuzzing and parallel requests.
5. **Decoder / Comparer:** analyse encodings, tokens and response differences.
6. Replay each role's requests with another role's session (Autorize).
7. Save evidence: right-click request, copy as curl; screenshot request and response side by side.

## Useful extensions

| Extension | Use |
| --- | --- |
| Autorize | Automatic authorisation comparisons across roles |
| Logger++ | Searchable log of all traffic |
| Param Miner | Hidden parameters and unkeyed headers |
| JWT Editor | Decode, tamper and re-sign JWTs |
| Turbo Intruder | Race conditions, high-speed fuzzing |
| Hackvertor | Encoding transforms inline |
| InQL | GraphQL schema and queries |
| Collaborator | Out-of-band interaction (SSRF, blind injection) |

## Request recipes

```bash
# Copy as curl, then script variations
curl -s -H 'Authorization: Bearer <A>' https://target/api/orders/1002
# Compare responses between two users
diff <(curl -s -H "Cookie: s=$A" https://t/me) <(curl -s -H "Cookie: s=$B" https://t/me)
# Parallel race test
seq 1 20 | xargs -P 20 -I{} curl -s -X POST https://t/redeem -d 'code=ONCE' -H "Cookie: s=$A"
```

## Other web tools

| Tool | Purpose |
| --- | --- |
| sqlmap | SQLi confirmation and extraction (after manual detection) |
| dalfox | XSS scanning |
| commix | Command injection testing |
| ffuf, feroxbuster | Content and parameter discovery |
| Nikto | Baseline web server checks |
| OWASP ZAP | Automated baseline scan, scriptable |
| testssl.sh | TLS configuration |
| jwt_tool | JWT attacks |
| Arjun | Parameter discovery |

## Evidence checklist per finding

- [ ] Exact request and response (headers and body)
- [ ] Screenshot with URL bar and timestamp visible
- [ ] Preconditions (role, data state)
- [ ] Secrets masked
- [ ] File saved to `evidence/<area>/VAPT-NNN-*.png`
