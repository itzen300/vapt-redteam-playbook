# A07:2025 Authentication Failures

**One line:** attackers can assume other users' identities through weak login, recovery or session handling. (Renamed from "Identification and Authentication Failures".)

| Field | Value |
| --- | --- |
| CWE | 287 Improper Authentication, 306 Missing Authentication, 307 No Lockout, 384 Session Fixation, 613 Insufficient Session Expiry, 640 Weak Recovery, 521 Weak Passwords |
| ATT&CK | T1110 Brute Force (.003 Password Spraying, .004 Credential Stuffing), T1078, T1539 |
| Typical CVSS | 7.5 to 9.8 |

## Variants

- No lockout or rate limit; username enumeration through messages or timing
- Weak password policy, default accounts, credential stuffing exposure
- Predictable, reusable or non-expiring reset tokens; reset link in Host header poisoning
- Session ID in URL, no regeneration at login (fixation), no invalidation at logout
- MFA bypass (skip step, reuse code, response manipulation, brute-force OTP)
- JWT flaws (`alg:none`, weak secret, no expiry check)
- Insecure "remember me", cookies without `Secure` / `HttpOnly` / `SameSite`

## Test steps

1. Compare error messages and response time for valid versus invalid usernames.
2. Test lockout and rate limiting with a small, safe attempt count in the lab.
3. Walk the reset flow: token entropy, expiry, reuse, binding to the account, Host header trust.
4. Capture a session before and after login (fixation); check logout and idle timeout.
5. Try to reach post-MFA pages without completing MFA; replay codes.
6. Decode and tamper with JWTs.

## PoC patterns

```bash
hydra -L users.txt -p 'Winter2026!' http-post-form \
  "/login:user=^USER^&pass=^PASS^:F=Invalid" -t 4        # spray one password, check lockout policy first
jwt_tool <token> -T                                       # tamper with claims
```

## Fix

Rate limit and lockout with monitoring, MFA (phishing-resistant where possible), breached-password checks, high-entropy single-use short-lived reset tokens, regenerate session IDs at login, invalidate server-side at logout, secure cookie flags.

## Interview one-liners

- Password spraying versus brute force: few passwords across many accounts versus many passwords on one account.
- Session fixation fix: issue a new session ID after authentication.

## Lab evidence

- [ ] Target: ______ | Finding ID: ______ | Evidence: `evidence/web/`
