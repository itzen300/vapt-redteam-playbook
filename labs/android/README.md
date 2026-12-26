# Android Lab

## Targets

| App | Focus |
| --- | --- |
| InsecureBankv2 | Storage, components, auth, network, with a back-end server |
| DIVA | Small collection of mobile flaws (storage, injection, hardcoding) |
| OWASP MASTG apps and crackmes | Runtime hooks, binary protection |

Download APKs from each project's official repository and keep them out of Git (`*.apk` is in `.gitignore`).

## Environment

Rooted Android emulator (AVD without Google Play image), `adb`, `apktool`, `jadx`, Frida, objection, drozer, Burp. MobSF for first-pass static analysis:

```bash
docker compose -f labs/android/docker-compose.yml up -d     # MobSF on http://127.0.0.1:8000
```

## Test plan

| # | MASVS area | Test | Mobile Top 10 | Finding ID | Done |
| --- | --- | --- | --- | --- | --- |
| 1 | PLATFORM | Manifest review: debuggable, backup, exported components | M8 | | ☐ |
| 2 | CODE | Decompile, search for hardcoded secrets and URLs | M1 | | ☐ |
| 3 | STORAGE | SharedPreferences, SQLite, files, logs, backups | M9 | | ☐ |
| 4 | NETWORK | Proxy traffic, cleartext, certificate validation, pinning bypass | M5 | | ☐ |
| 5 | AUTH | Local auth bypass with Frida, session handling, back-end IDOR | M3 | | ☐ |
| 6 | PLATFORM | Exported activities, providers and deep links with drozer and `adb` | M4, M8 | | ☐ |
| 7 | CRYPTO | Key storage, static keys, weak algorithms | M10 | | ☐ |
| 8 | RESILIENCE | Root detection, tamper checks, obfuscation level | M7 | | ☐ |
| 9 | PRIVACY | Data in logs, clipboard, screenshots, analytics | M6 | | ☐ |
| 10 | API | Run the API checklist against the app's back end | API Top 10 | | ☐ |

Notes: [../../notes/mobile/android-testing.md](../../notes/mobile/android-testing.md), [mobile-top10-2024](../../notes/mobile/mobile-top10-2024.md).

## Outputs

`evidence/android/` (annotated screenshots and Frida output), `findings/`, MobSF report export in `scans/`.
