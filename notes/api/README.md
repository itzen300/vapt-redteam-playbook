# API Security Notes

| File | Topic |
| --- | --- |
| [api-top10-2023.md](api-top10-2023.md) | OWASP API Security Top 10 (2023): what, test, fix for each risk |
| [jwt-oauth-graphql.md](jwt-oauth-graphql.md) | JWT, OAuth 2.0 and GraphQL testing notes |

## API testing workflow

1. **Discover:** OpenAPI or Swagger files, JavaScript, mobile app traffic, Postman collections, old versions (`/v1/`, `/beta/`).
2. **Map:** list endpoints, methods, parameters, roles and object types in a table.
3. **Authenticate as at least two users plus admin;** save tokens.
4. **Test authorisation first** (BOLA, function-level, property-level); this is where most real API findings live.
5. **Test authentication, input handling, rate limits, business flows, SSRF, misconfiguration.**
6. **Report** with the exact request and response pair.

## Starter commands

```bash
# Find API paths and parameters
ffuf -u https://target/api/FUZZ -w api-endpoints.txt -mc 200,201,204,301,401,403,405
arjun -u https://target/api/users -m GET
# Import a spec into Burp or Postman
curl -s https://target/openapi.json | jq '.paths | keys'
```

Tools: Burp Suite with Autorize and JWT Editor, Postman, ffuf, Arjun, Kiterunner, jwt_tool, InQL (GraphQL).
