# A01:2025 Broken Access Control

**One line:** the server fails to enforce who may do what. Still the top category in 2025, and SSRF now sits inside it.

| Field | Value |
| --- | --- |
| CWE | 862 Missing Authorization, 863 Incorrect Authorization, 639 User-Controlled Key (IDOR), 284, 22 Path Traversal, 352 CSRF, 918 SSRF |
| ATT&CK | T1190 Exploit Public-Facing Application, T1078 Valid Accounts |
| Typical CVSS | 6.5 to 8.8 |

## Variants

- **IDOR / BOLA:** change an object ID to read or edit another user's data.
- **Vertical escalation:** normal user reaches admin function (`/admin`, role parameter).
- **Function-level gaps:** UI hides a button, API still accepts the call.
- **Path traversal and forced browsing:** `../`, unlinked URLs, backup files.
- **Mass assignment:** client sends `role=admin` and the server binds it.
- **CSRF:** browser sends a state-changing request the user did not intend.
- **SSRF:** server fetches an attacker-supplied URL (internal ports, cloud metadata).
- **Metadata tampering:** JWT claims, hidden fields, cookies carrying role.

## Test steps

1. Create two normal users and one admin. Record every object ID each owns.
2. Replay user A's requests with user B's session (Burp Autorize or Repeater).
3. Replay admin requests with a normal session and with no session.
4. Change HTTP method (GET, POST, PUT, DELETE) and content type.
5. Test every ID format: numeric, UUID, email, filename. UUIDs are not authorisation; look for leaks.
6. Add extra JSON fields (`"role":"admin"`, `"isAdmin":true`) to create and update calls.
7. For each URL-taking parameter, point it at your own listener, then at `127.0.0.1` and metadata addresses.

## PoC patterns

```http
GET /api/orders/1002 HTTP/1.1          # user A owns 1001, reads 1002
Cookie: session=<user A>

PUT /api/profile HTTP/1.1
{"name":"a","role":"admin"}            # mass assignment probe

GET /fetch?url=http://169.254.169.254/latest/meta-data/   # SSRF probe (lab cloud only)
```

## Tools

Burp Repeater, Autorize, AuthMatrix, ffuf (`-w ids.txt -u https://t/api/orders/FUZZ`), Collaborator or `interactsh` for SSRF callbacks.

## Fix

Check ownership and role on the server for every request, deny by default, use indirect references where useful, allowlist outbound destinations, block link-local and private ranges, require CSRF tokens plus `SameSite`.

## Interview one-liners

- IDOR versus BOLA: same flaw; BOLA is the API-world name (API1:2023).
- Why UUIDs do not fix IDOR: unguessable is not authorised.
- CSRF versus SSRF: CSRF abuses the user's browser; SSRF abuses the server's network position.

## Lab evidence

- [ ] Target: ______ | Finding ID: ______ | Evidence: `evidence/web/`
