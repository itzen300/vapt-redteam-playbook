# Mobile Security Notes

| File | Topic |
| --- | --- |
| [mobile-top10-2024.md](mobile-top10-2024.md) | OWASP Mobile Top 10 (2024) with test and fix for each |
| [android-testing.md](android-testing.md) | Android setup, static and dynamic testing, Frida, drozer, storage |
| [ios-basics.md](ios-basics.md) | iOS test environment, binary and storage checks |

References: OWASP MASVS (what to verify) and MASTG (how to test). Report mobile findings with both the Mobile Top 10 category and the MASVS area.

Always test the **back-end APIs** the app calls as well: pass every API check from [../api](../api/) because most serious mobile findings sit server side.
