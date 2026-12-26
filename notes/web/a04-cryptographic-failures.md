# A04:2025 Cryptographic Failures

**One line:** sensitive data is not protected, or protection is broken (weak algorithms, bad keys, no TLS).

| Field | Value |
| --- | --- |
| CWE | 327 Broken Algorithm, 326 Weak Key Strength, 319 Cleartext Transmission, 798 Hardcoded Credentials, 330 Weak Randomness, 759 Unsalted Hash |
| ATT&CK | T1040 Network Sniffing, T1552 Unsecured Credentials, T1110.002 Password Cracking |
| Typical CVSS | 5.3 to 9.1 |

## Quick reference

| Concept | Do | Avoid |
| --- | --- | --- |
| Password storage | Argon2id, bcrypt, scrypt, PBKDF2 | MD5, SHA-1, unsalted SHA-256 |
| Symmetric | AES-GCM, ChaCha20-Poly1305 | DES, RC4, ECB mode |
| Asymmetric | RSA 2048+, ECDSA P-256, Ed25519 | RSA 1024, DSA |
| Transport | TLS 1.2 and 1.3, HSTS | SSL, TLS 1.0 and 1.1, weak ciphers |
| Randomness | CSPRNG (`secrets`, `/dev/urandom`) | `Math.random`, time seeds |
| Encoding | Not security | Base64 as "encryption" |

## Test steps

1. TLS scan: protocol versions, ciphers, certificate chain, HSTS.
2. Find sensitive data over HTTP, in URLs, in logs, in local storage and mobile storage.
3. Inspect tokens: is a "random" value predictable, sequential or a Base64 of user data?
4. Look for hardcoded keys in JavaScript, mobile binaries and repositories.
5. Check password hashes recovered in the lab: algorithm, salt, cost. Crack in the lab to show impact.
6. Look for ECB patterns (identical plaintext blocks give identical ciphertext), padding oracle behaviour.

## PoC patterns

```bash
testssl.sh --quiet https://target
nmap --script ssl-enum-ciphers -p 443 target
hashid '$2y$10$...'                  # identify hash type
hashcat -m 0 hashes.txt rockyou.txt  # 0 MD5, 100 SHA1, 1000 NTLM, 3200 bcrypt, 1800 sha512crypt
```

## Fix

TLS 1.2+ everywhere, HSTS, modern password hashing with per-user salt, key management service for keys, rotate leaked keys, remove secrets from code, use vetted libraries and never custom crypto.

## Interview one-liners

- Hashing versus encryption versus encoding: one-way integrity, reversible with key, reversible without key.
- Why bcrypt over SHA-256 for passwords: deliberately slow and salted, so cracking costs more.

## Lab evidence

- [ ] Target: ______ | Finding ID: ______ | Evidence: `evidence/web/`
