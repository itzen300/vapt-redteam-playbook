# A06:2025 Insecure Design

**One line:** the flaw is in the design or workflow, so no amount of correct coding fixes it. Found by thinking like an abuser, not by scanning.

| Field | Value |
| --- | --- |
| CWE | 840 Business Logic Errors, 799 Improper Interaction Frequency, 770 Allocation Without Limits, 434 Unrestricted Upload, 501 Trust Boundary Violation |
| ATT&CK | T1190, T1499 (resource abuse) |
| Typical CVSS | 4.3 to 8.8, judged by business impact |

## Variants

- Skippable steps in a workflow (go straight to the payment-success page)
- Price, quantity or discount manipulation (negative numbers, repeated coupons)
- Missing rate limits on login, OTP, reset, SMS, search
- Race conditions (double spend, limit overrun)
- Trusting client-side checks and hidden fields
- Predictable or reusable reset tokens and invitation links
- Unlimited file size, count or processing cost

## Test steps

1. Write the intended flow, then list every assumption (order of steps, who calls what, what is unique).
2. Break each assumption: repeat, skip, reorder, parallelise, negate, overflow.
3. Parallel requests for single-use actions (Burp Repeater "send group in parallel", Turbo Intruder).
4. Compare client-side limits to server-side enforcement.

## PoC patterns

```http
POST /cart/apply-coupon  (send 20 requests in parallel with the same one-use code)
POST /checkout {"items":[{"id":7,"qty":-1}],"total":-10}
POST /otp/verify {"otp":"000000"} ... loop 000000-999999 with no lockout
```

## Fix

Threat model features early, server-side state machine for workflows, rate and quota limits, idempotency keys and database locks for single-use actions, abuse-case tests in CI.

## Interview one-liners

- Insecure design versus insecure implementation: a correct implementation of a flawed design is still vulnerable.
- Business-logic bugs evade scanners, which is why manual testing finds them.

## Lab evidence

- [ ] Target: ______ | Finding ID: ______ | Evidence: `evidence/web/`
