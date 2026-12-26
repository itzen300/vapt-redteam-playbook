# JWT, OAuth 2.0 and GraphQL

## JWT

Structure: `base64url(header).base64url(payload).signature`. The payload is readable, not encrypted.

| Test | What to try | Expected safe behaviour |
| --- | --- | --- |
| `alg:none` | Set `"alg":"none"`, drop the signature | Rejected |
| Algorithm confusion | RS256 token re-signed as HS256 using the public key | Rejected |
| Weak HMAC secret | Crack with wordlist | Long random secret |
| Claim tampering | Change `sub`, `role`, `exp` | Signature check fails |
| Missing expiry check | Replay an expired token | Rejected |
| `kid` / `jku` / `x5u` abuse | Point the header at an attacker key or file | Header values not trusted |
| Token reuse after logout | Replay old token | Revocation or short life |

```bash
jwt_tool <token> -M at                                 # run common attack set (lab)
hashcat -m 16500 jwt.txt rockyou.txt                   # crack HS256 secret
echo '<payload-part>' | base64 -d 2>/dev/null | jq .   # read claims
```

## OAuth 2.0 and OpenID Connect

| Check | Why |
| --- | --- |
| `redirect_uri` exact-match validation | Open redirect leaks the code or token |
| `state` parameter present and verified | Prevents login CSRF |
| Authorization code with PKCE | Stops code interception, required for public clients |
| Implicit flow in use | Tokens in URL fragments; avoid |
| Scope enforcement | Token scope limits actual API access |
| Token storage (browser, mobile) | Local storage versus secure storage |
| Refresh token rotation and revocation | Limits stolen-token window |
| Client secret exposed in a mobile app or JS | Public client cannot keep secrets |

## GraphQL

| Test | Probe |
| --- | --- |
| Introspection enabled | `{__schema{types{name fields{name}}}}` |
| Field suggestions leak schema | Misspell a field and read the hint |
| Authorisation per field and object | Query another user's object by ID |
| Batching and aliases bypass rate limits | `query{a:login(...){t} b:login(...){t} ...}` |
| Query depth and cost | Deeply nested query against a relationship loop |
| Injection in arguments | SQL, NoSQL and command probes in variables |
| CSRF on GET or form-encoded mutation | Mutation accepted without custom header |

Tools: InQL, GraphQL Voyager, Burp GraphQL support, `graphql-cop`.

## Fix summary

Verify signature and `alg` server-side with a fixed allowlist, long random or asymmetric keys, short expiry plus refresh rotation, exact redirect URI match, PKCE, disable introspection in production, depth and cost limits, per-field authorisation.

## Lab evidence

- [ ] Target: ______ | Finding IDs: ______ | Evidence: `evidence/api/`
