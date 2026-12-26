# OWASP Mobile Top 10 (2024)

Source: [OWASP Mobile Top 10](https://owasp.org/www-project-mobile-top-10/).

| ID | Risk | Android test | iOS test | Fix |
| --- | --- | --- | --- | --- |
| M1 | Improper Credential Usage | Hardcoded keys and passwords in decompiled code, resources | Strings, plist, binary | Keep secrets server side, per-user tokens, secure storage |
| M2 | Inadequate Supply Chain Security | Review SDKs and libraries, `build.gradle`, SBOM | Pods and frameworks, entitlements | Vet and pin dependencies, SCA in CI |
| M3 | Insecure Authentication / Authorization | Bypass local checks with Frida, call APIs without session, IDOR on APIs | same | Server-side enforcement, never trust client checks |
| M4 | Insufficient Input / Output Validation | Injection via intents, deep links, WebView, SQLite | URL schemes, universal links, WKWebView | Validate and encode, parameterised queries |
| M5 | Insecure Communication | Cleartext traffic, weak TLS validation, missing pinning | ATS exceptions, pinning bypass test | TLS 1.2+, correct certificate validation, pinning as defence in depth |
| M6 | Inadequate Privacy Controls | Excess data collection, leaks to logs, clipboard, analytics | same | Data minimisation, redaction, consent |
| M7 | Insufficient Binary Protections | Repack and re-sign, tamper, no obfuscation, no root detection | Class dump, jailbreak detection bypass | Obfuscation, integrity checks, runtime protection (resilience, not security) |
| M8 | Security Misconfiguration | `debuggable`, `allowBackup`, exported components, permissive network config | ATS off, debug entitlements | Hardened manifest and config |
| M9 | Insecure Data Storage | SharedPreferences, SQLite, files, external storage, backups | plist, Keychain misuse, NSUserDefaults | Keystore and Keychain, encrypted storage, no sensitive data at rest |
| M10 | Insufficient Cryptography | Static keys, ECB, weak hashes, custom crypto | CommonCrypto misuse | Vetted libraries, keys in Keystore or Keychain |

## Reporting tip

Cite: Mobile Top 10 ID, MASVS area (STORAGE, CRYPTO, AUTH, NETWORK, PLATFORM, CODE, RESILIENCE, PRIVACY), CWE, and the platform and app version tested.

## Lab evidence

- [ ] App: ______ | Finding IDs: ______ | Evidence: `evidence/android/`
