# iOS Basics

Android is the primary practical track; these notes cover iOS enough to discuss and to run a basic assessment on a jailbroken lab device.

## Environment

| Need | Notes |
| --- | --- |
| Device | Jailbroken lab iPhone (checkra1n-class devices) or Corellium-style virtual device |
| Tools | Frida, objection, `ipatool` or decrypted IPA, `class-dump`, Hopper or Ghidra, MobSF, Burp |
| Practice apps | DVIA-v2, OWASP MASTG iOS apps |

## Checks

| Area | What to check | How |
| --- | --- | --- |
| Binary | PIE, stack canary, ARC enabled | `otool -hv`, objection |
| Info.plist | ATS exceptions (`NSAllowsArbitraryLoads`), URL schemes, usage descriptions | Read plist |
| Storage | Plist, NSUserDefaults, SQLite, Core Data, caches, snapshots | File system browse, objection `env` |
| Keychain | Data stored with weak accessibility (`kSecAttrAccessibleAlways`) | `ios keychain dump` in objection |
| Transport | Pinning, TLS validation | Proxy plus Frida/objection pinning bypass |
| Runtime | Jailbreak detection, biometric bypass | Frida hooks on `LocalAuthentication` |
| URL handling | Custom schemes and universal links injection | `xcrun simctl openurl`, device tests |
| Logs and pasteboard | Sensitive data in syslog or clipboard | Console, pasteboard dump |

```bash
objection -g <bundle-id> explore
  ios sslpinning disable
  ios keychain dump
  ios cookies get
  env
```

## Common iOS findings

Sensitive data in `NSUserDefaults`, keychain items with weak accessibility, ATS disabled, no certificate validation, secrets in the binary, sensitive screen visible in app switcher snapshot, weak local authentication logic bypassable with a runtime hook.

## Lab evidence

- [ ] App: ______ | Finding IDs: ______ | Evidence: `evidence/android/` (or add `evidence/ios/`)
