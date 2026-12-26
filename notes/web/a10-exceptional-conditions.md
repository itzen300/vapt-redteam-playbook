# A10:2025 Mishandling of Exceptional Conditions

**One line:** the application fails unsafely when something abnormal happens (errors, timeouts, odd input, resource exhaustion). New category in 2025.

| Field | Value |
| --- | --- |
| CWE | 209 Error Message Information Exposure, 391 Unchecked Error Condition, 636 Not Failing Securely (fail open), 755 Improper Exception Handling, 248 Uncaught Exception |
| ATT&CK | T1190, T1499 Endpoint Denial of Service |
| Typical CVSS | 3.7 to 9.8 depending on what the failure exposes or allows |

## Variants

- **Fail open:** an authorisation or validation call throws and the request is allowed through.
- Verbose errors leaking paths, queries, versions, internal hostnames
- Unhandled exceptions causing crashes or partial state (money debited, order not created)
- Resource exhaustion from unbounded input, regex backtracking, deep JSON, zip bombs
- Inconsistent handling between components (WAF versus app parsing differences)
- Missing timeouts and retries that amplify failures

## Test steps

1. Send malformed input: wrong types, nulls, huge values, unexpected encodings, empty bodies, duplicated parameters.
2. Break dependencies in the lab (stop the database or auth service) and watch whether protected pages stay protected.
3. Interrupt multi-step actions halfway and check state consistency.
4. Read every error page and header for internal detail.
5. Send oversized and deeply nested payloads against a non-shared lab target and watch resource usage.

## PoC patterns

```bash
curl -s -X POST http://127.0.0.1:3000/api/login -H 'Content-Type: application/json' -d '{"email":null,"password":[]}'
curl -s "http://127.0.0.1:3000/item?id=%00"
python3 -c "print('['*5000 + ']'*5000)" | curl -s -X POST http://127.0.0.1:3000/api/x -d @-
```

## Fix

Fail closed (deny on error), centralised exception handling, generic client error messages with correlation IDs, input size and depth limits, timeouts, transactional operations, tests for failure paths.

## Interview one-liners

- Fail open versus fail closed: when the check breaks, does the system allow or deny?
- Why detailed errors are risky: they hand an attacker the schema and stack.

## Lab evidence

- [ ] Target: ______ | Finding ID: ______ | Evidence: `evidence/web/`
