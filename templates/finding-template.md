# VAPT-NNN: <Flaw> in <component> allows <impact>

| Field | Value |
| --- | --- |
| ID | VAPT-NNN |
| Severity | Critical / High / Medium / Low |
| CVSS 3.1 | `CVSS:3.1/AV:_/AC:_/PR:_/UI:_/S:_/C:_/I:_/A:_` = score |
| CWE | CWE-___ |
| OWASP | A0_:2025 / API_:2023 / M_:2024 |
| ATT&CK | T____ (if relevant) |
| Affected | URL, parameter, host, role, app version |
| Found by | Manual / Scanner / Both |
| Status | Open / Fixed (retest) |

## Description

What the flaw is and the root cause, in two to four sentences.

## Reproduction steps

1. Precondition (role, data state).
2. Exact request:

```http
METHOD /path HTTP/1.1
Host: lab-target
...
```

3. Observed response:

```http
HTTP/1.1 200 OK
...
```

4. Why this proves the flaw.

## Evidence

![evidence](../evidence/<area>/VAPT-NNN-01.png)

## Impact

What an attacker gains, in business terms. Chain with other findings where relevant.

## Remediation

Specific change. Include a code or configuration snippet.

```text
vulnerable:  <code>
fixed:       <code>
```

## Retest

| Date | Result | Notes |
| --- | --- | --- |
| | Resolved / Partial / Not resolved / Mitigated only | |

## References

CWE link, OWASP page, vendor advice.
