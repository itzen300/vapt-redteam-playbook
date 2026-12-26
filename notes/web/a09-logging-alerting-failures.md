# A09:2025 Security Logging & Alerting Failures

**One line:** attacks leave no usable record or raise no alert, so breaches go undetected. (Renamed from "Logging and Monitoring Failures"; alerting is now explicit.)

| Field | Value |
| --- | --- |
| CWE | 778 Insufficient Logging, 117 Log Neutralization, 532 Sensitive Information in Log, 223 Omission of Security-Relevant Information |
| ATT&CK | Defence gaps across tactics, especially Stealth and Defense Impairment (v19+) |
| Typical CVSS | Usually reported as Low or informational unless it blocks detection of a proven attack |

## What to check

- Are logins, failures, access-control denials, input validation failures and admin actions logged?
- Do logs include time, user, source IP, action and result, and are they tamper-resistant?
- Is anything alerting on spikes of failures, impossible travel, privilege changes?
- Do logs contain secrets (passwords, tokens, personal data)?
- Can an attacker inject fake log lines (CRLF)?

## Test steps (purple-team style)

1. Run a noisy attack in the lab (brute force, scanning, SQLi) and check what the application and server logged.
2. Run a quiet attack (single IDOR, slow password spray) and check whether anything alerted.
3. Review log content for sensitive data.
4. Try CRLF in a logged field to forge an entry.
5. Record the gap and map it to the technique you used (ATT&CK ID) so a defender can write a detection.

## PoC patterns

```bash
# Generate events for detection testing, then check SIEM/log pipeline
for i in $(seq 1 20); do curl -s -o /dev/null -d "u=admin&p=bad$i" http://127.0.0.1:3000/login; done
# Log injection probe
curl -s "http://127.0.0.1:3000/search?q=test%0d%0a[INFO]%20admin%20logged%20in"
```

## Fix

Central log pipeline, structured logs, alerts on defined security events, protected log storage, redact sensitive fields, tested incident response, detection rules tied to ATT&CK.

## Interview one-liners

- Why this category matters to a pentester: reporting "attack not detected" is a finding for the blue team.
- Detection versus prevention: logging does not stop attacks, it shortens dwell time.

## Lab evidence

- [ ] Target: ______ | Finding ID: ______ | Evidence: `evidence/web/` (link the SOC lab detections here when available)
