# PRD: "Where's my money?" payment status tracker

| | |
| --- | --- |
| Product | PhonePe Android app (portfolio exercise, not affiliated with PhonePe) |
| Author | Suvash Chandra Yadav |
| Status | Draft for review |
| Evidence | [insights.md](insights.md), [prioritization.md](prioritization.md) |

## 1. Problem

When a UPI payment fails or stalls after money leaves the user's bank, the app says little more than "failed" or "processing". Users don't know whether the money is lost, who has it, or when it will come back. They check their balance repeatedly, retry (and sometimes pay twice), contact support, and leave 1-star reviews.

Evidence from 4 weeks of Play Store reviews (15 Nov to 12 Dec 2026):

- "Payment failed / balance wrong" is **18.2%** of PhonePe's actionable low-star reviews (113 reviews), averaging **1.32 stars**.
- It is rising: 25 reviews in the week of 15 Nov, 37 in the week of 6 Dec.
- In users' words: *"main 40000 is stuck, amount is debited and in phone pay it is showing failed transaction"*; *"baar baar payment under process chala jaa rha hai"* (it keeps saying "under process").

RBI already requires banks to auto-reverse failed UPI debits within **T+1 day for person-to-person transfers** and **T+5 days for merchant payments**, with ₹100 per day of compensation after that ([RBI circular, 20 Sep 2019](https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=11693&Mode=0)). Users simply aren't told.

## 2. Users and jobs to be done

- **Primary:** an everyday UPI user whose payment just failed or is pending. Job: *"When money leaves my account and the payment doesn't go through, I want to know exactly where it is and when it comes back, so I can stop worrying and avoid paying twice."*
- **Secondary:** a small merchant waiting for a customer's payment to show up.
- **Internal:** the support team, which gets the "where is my money" contacts.

## 3. Goals and non-goals

**Goals**

1. Every failed or pending debit shows a clear status, the reason in plain words, and a dated "money back by" promise.
2. Fewer duplicate payments and support contacts after a failed payment.
3. Fewer 1-star reviews about missing money.

**Non-goals (this release)**

- Changing how banks or NPCI process reversals (outside our control).
- Fixing balance-check errors caused by bank servers (separate investigation).
- Disputes about wrong recipients, fraud or merchant refunds.

## 4. Solution

A status card on every non-successful transaction, plus proactive notifications.

1. **Status timeline** on the transaction screen: *Debited from your bank (10:42)* → *Not received by beneficiary* → *Reversal requested* → *Money back by Tue 16 Dec* → *Reversed*.
2. **Plain-language reason** mapped from the UPI response code (for example "the receiver's bank did not respond") instead of a raw error.
3. **"Money back by" date** computed from the RBI timeline (T+1 or T+5 working days) and shown in bold.
4. **Retry guard:** if a payment to the same payee for the same amount is still pending, warn before a new attempt: "Your earlier ₹1,695 is still on its way back. Pay again anyway?"
5. **Proactive notifications** when the status changes and on the reversal date.
6. **Escalation:** if the date passes, one tap raises a ticket pre-filled with the UTR and status history, and shows the user their right to compensation.

## 5. Requirements

| # | Requirement | Priority |
| --- | --- | --- |
| R1 | Show the status timeline for every transaction in failed, pending or deemed-success state | Must |
| R2 | Map the 20 most frequent UPI failure codes to plain-language reasons in English and Hindi | Must |
| R3 | Compute and display the "money back by" date (P2P: T+1, P2M: T+5, working days) | Must |
| R4 | Push notification on each status change and when the reversal completes | Must |
| R5 | Retry guard for same payee + same amount within 24 hours of a pending debit | Should |
| R6 | One-tap escalation with UTR and history pre-filled once the date passes | Should |
| R7 | Remaining 10 Indian languages for reason text | Could |

## 6. Success metrics

- **Primary:** share of failed or pending debits followed by a support contact within 7 days. Target: **down 30%** in 8 weeks.
- **Secondary:** duplicate-payment rate after a failure (same payee and amount within 30 minutes), **down 25%**; "missing money" 1-star reviews per week (measured with this repo's tagger), **down 30%**.
- **Guardrails:** payment success rate unchanged; transaction screen load time under 300 ms at p95; no rise in "money back by" promises that are missed (target under 2%).

## 7. Experiment and rollout

1. **Shadow mode, 2 weeks:** compute statuses and dates without showing them; check that predicted dates match actual reversals at least 98% of the time.
2. **A/B test, 4 weeks:** 50/50 split of users who hit a failed or pending debit. About 25,000 affected users per arm gives enough power to detect a 15% relative drop in support contacts (sizing to be checked against real base rates).
3. **Ramp** to 100% if the primary metric moves and guardrails hold.

## 8. Risks

| Risk | Mitigation |
| --- | --- |
| A bank misses the RBI deadline, so our promised date is wrong | Word it as "expected by", show escalation and the compensation right when it passes, track the miss rate as a guardrail |
| Status data from some banks arrives late | Show "checking with your bank" with a timestamp rather than a wrong state |
| The retry guard blocks an urgent real payment | It warns, never blocks; measure how often users override it |

## 9. Open questions

1. How fresh is the reversal status we receive from each bank and NPCI?
2. What share of today's "where's my money" support contacts resolve themselves within T+1?
3. Does legal approve showing the compensation right in-app?
