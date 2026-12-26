# A08:2025 Software or Data Integrity Failures

**One line:** code or data is trusted without verifying its integrity, such as untrusted deserialisation, unsigned updates or tamperable state.

| Field | Value |
| --- | --- |
| CWE | 502 Deserialization of Untrusted Data, 345 Insufficient Verification of Data Authenticity, 353 Missing Integrity Check, 829 |
| ATT&CK | T1190, T1059, T1195 |
| Typical CVSS | 7.5 to 9.8 (deserialisation RCE is critical) |

## Variants

- **Insecure deserialisation:** Java (`ObjectInputStream`), PHP (`unserialize`), Python (`pickle`), .NET (`BinaryFormatter`), Node
- Trusting serialised objects in cookies, hidden fields or API bodies (client-controlled state)
- Updates, plugins or CI artifacts fetched without signature or hash check
- Unsigned or weakly signed JWTs and cookies
- Auto-update and CDN scripts without SRI
- Mutable pipeline definitions anyone can edit

## Test steps

1. Spot serialised data: Java `rO0AB` / `aced0005`, PHP `O:4:"User"`, Python pickle opcodes, .NET `AAEAAAD`.
2. Decode, change a field (role, price), re-encode, resend. Check whether integrity is verified.
3. For gadget-based RCE use known payload generators in the lab only, with a harmless command (`id`, DNS callback).
4. Check update and download mechanisms for signature validation.
5. Check scripts and stylesheets from third parties for SRI attributes.

## PoC patterns

```bash
echo 'rO0AB...' | base64 -d | xxd | head          # confirm Java serialisation magic bytes
ysoserial CommonsCollections5 'curl http://127.0.0.1:8000/x' | base64   # lab only
```

```python
# Python pickle risk demonstration (lab only): never unpickle untrusted data
import pickle, os
class P:
    def __reduce__(self): return (os.system, ("id",))
```

## Fix

Do not deserialise untrusted data; use data-only formats (JSON) with schema validation; sign and verify serialised data and updates; SRI for third-party scripts; protect and review CI/CD definitions.

## Interview one-liners

- Why pickle on untrusted input is RCE: deserialisation can call arbitrary callables.
- Integrity versus confidentiality: encrypted but unauthenticated data can still be modified.

## Lab evidence

- [ ] Target: ______ | Finding ID: ______ | Evidence: `evidence/web/`
