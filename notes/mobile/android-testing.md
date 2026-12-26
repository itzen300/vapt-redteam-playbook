# Android Testing Notes

## Lab setup

| Item | Choice |
| --- | --- |
| Device | Rooted emulator (AVD without Google Play image) or a rooted spare phone |
| Tools on host | `adb`, `apktool`, `jadx`, `frida-tools`, `objection`, `drozer`, MobSF, Burp |
| Practice apps | InsecureBankv2, DIVA, DVIA-style Android apps, OWASP MASTG apps and crackmes |

```bash
adb devices
adb install app.apk
adb shell pm list packages | grep <name>
adb shell dumpsys package <pkg> | grep -iE 'version|debuggable|permission'
adb pull $(adb shell pm path <pkg> | cut -d: -f2) base.apk
```

## Static analysis

```bash
apktool d app.apk -o out/                 # smali, manifest, resources
jadx -d jadx-out app.apk                  # readable Java/Kotlin
grep -rniE 'api[_-]?key|secret|password|token|AKIA|BEGIN (RSA|PRIVATE)' jadx-out/ out/res | head -50
```

### AndroidManifest.xml checklist

| Attribute | Risk when set |
| --- | --- |
| `android:debuggable="true"` | Attach debugger, run code in app context |
| `android:allowBackup="true"` | Data extraction through `adb backup` |
| `android:usesCleartextTraffic="true"` | HTTP allowed |
| `android:exported="true"` on activity, service, receiver, provider without permission | Other apps can invoke it |
| `<intent-filter>` with browsable scheme | Deep link entry point, test for injection |
| Dangerous permissions | Excess collection (M6) |
| Network security config trusting user CAs | MITM easier |

## Dynamic analysis

1. **Proxy:** set the device proxy to Burp. On Android 7+ apps ignore user CAs by default; install the Burp CA as a **system** CA on the rooted lab device, or bypass with Frida.
2. **Pinning bypass:** `objection -g <pkg> explore` then `android sslpinning disable`; or a Frida script.
3. **Runtime hooks:** Frida to bypass root detection, biometric checks, license checks.
4. **Component testing:** drozer to list and call exported components.

```bash
frida-ps -Uai                                     # list apps
frida -U -f <pkg> -l bypass.js --no-pause         # spawn and hook
objection -g <pkg> explore
drozer console connect
  run app.package.attacksurface <pkg>
  run app.activity.start --component <pkg> <exported.Activity>
  run scanner.provider.injection -a <pkg>
adb shell am start -a android.intent.action.VIEW -d "myapp://path?x=1" <pkg>   # deep link test
```

## Data storage checks

```bash
adb shell run-as <pkg> ls -R /data/data/<pkg>      # works only for debuggable apps; otherwise use root
adb shell su -c 'ls -R /data/data/<pkg>'
adb shell su -c 'cat /data/data/<pkg>/shared_prefs/*.xml'
adb shell su -c 'sqlite3 /data/data/<pkg>/databases/<db> .dump'
adb logcat | grep -iE 'password|token|session'     # sensitive data in logs
```

Check also: external storage (`/sdcard/Android/data/<pkg>`), keyboard cache, screenshots in recents, clipboard, WebView cache.

## WebView checks

`setJavaScriptEnabled(true)`, `addJavascriptInterface`, `setAllowFileAccess`, loading untrusted URLs, missing URL allowlist.

## Binary protections

Test root detection, emulator detection, repackaging and re-signing, debugger detection and obfuscation level. Report as resilience gaps (M7), not as exploitable vulnerabilities by themselves.

## Automated

```bash
docker run -it --rm -p 127.0.0.1:8000:8000 opensecurity/mobile-security-framework-mobsf:latest   # upload the APK, then validate every hit by hand
```

## Lab evidence

- [ ] App: ______ | Finding IDs: ______ | Evidence: `evidence/android/`
