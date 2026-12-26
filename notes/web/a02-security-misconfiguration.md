# A02:2025 Security Misconfiguration

**One line:** insecure defaults, missing hardening or exposed management surface. Moved up from #5 to #2 in 2025.

| Field | Value |
| --- | --- |
| CWE | 16 Configuration, 611 XXE, 489 Active Debug Code, 942 Permissive CORS, 1004, 548 Directory Listing |
| ATT&CK | T1190, T1078 (default accounts), T1552 Unsecured Credentials |
| Typical CVSS | 3.7 to 9.8 (default admin credentials are critical) |

## Variants

- Default credentials and sample apps left installed
- Directory listing, backup and config files (`.git/`, `.env`, `*.bak`, `web.config`)
- Verbose errors and stack traces, debug mode on
- Missing security headers (CSP, HSTS, `X-Content-Type-Options`, `frame-ancestors`)
- Permissive CORS (`Access-Control-Allow-Origin` reflected with credentials)
- XML parser allows external entities (XXE)
- Open cloud storage, admin consoles on the internet, unnecessary HTTP methods
- Weak TLS versions and ciphers

## Test steps

1. Fingerprint stack and versions; try default credentials for each product.
2. Forced browsing for `/.git/HEAD`, `/.env`, `/server-status`, `/actuator`, `/swagger`, `/phpinfo.php`, `/admin`.
3. Send malformed input and wrong methods; read error pages.
4. Check headers and cookie flags; run TLS test.
5. CORS: send `Origin: https://evil.example` and see whether it is reflected with `Allow-Credentials: true`.
6. XXE: submit an XML body with an external entity pointing at a harmless local file in the lab.

## PoC patterns

```bash
curl -sI https://target | grep -iE 'content-security|strict-transport|x-content|x-frame'
curl -s -H 'Origin: https://evil.example' -I https://target/api/me | grep -i access-control
./testssl.sh --quiet https://target
ffuf -u https://target/FUZZ -w common.txt -mc 200,301,403 -fs 0
```

```xml
<?xml version="1.0"?><!DOCTYPE d [<!ENTITY x SYSTEM "file:///etc/hostname">]><d>&x;</d>
```

## Tools

Nikto, Nuclei (misconfiguration templates), testssl.sh, ffuf, Burp (Logger, Param Miner), `securityheaders` style checks (`scripts/security_headers.py`).

## Fix

Hardened baseline per environment, remove defaults and samples, disable debug and directory listing, generic error pages, strict CORS allowlist, disable DTDs in XML parsers, automated configuration scanning in CI.

## Interview one-liners

- Why a missing header alone is usually Low: it removes a layer; impact needs another bug.
- XXE root cause: parser resolves external entities; fix is parser configuration.

## Lab evidence

- [ ] Target: ______ | Finding ID: ______ | Evidence: `evidence/web/`
