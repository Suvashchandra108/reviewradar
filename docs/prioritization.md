# Prioritization: what PhonePe should fix first

Framing: I am the PM for PhonePe's core payments app with one squad for the next quarter. The question is which customer problem to take on first.

## RICE scores

**Reach** is measured: PhonePe low-star reviews about the theme in the 4-week window (a proxy for how many users hit it, not the count itself). **Impact** (0.5 to 3), **Confidence** (0 to 1) and **Effort** (person-months) are judgment calls, explained below. You can change them in the dashboard's "Prioritize" tab.

| Rank | Opportunity | Reach | Impact | Confidence | Effort | RICE |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Payment status tracker + auto-reversal ETA | 113 | 3 | 0.7 | 2 | **118.6** |
| 2 | Fee transparency before you pay | 60 | 2 | 0.8 | 1 | **96.0** |
| 3 | Post-update stability programme | 184 | 2 | 0.5 | 4 | 46.0 |
| 4 | Self-serve account unblock and recovery | 73 | 3 | 0.5 | 3 | 36.5 |
| 5 | Rewards that feel real | 41 | 1 | 0.8 | 1 | 32.8 |
| 6 | Escalate to a human in 2 taps | 44 | 2 | 0.6 | 2 | 26.4 |

## Why these judgments

- **Payment status tracker.** Impact 3 because it is the user's own money and the trust in the whole app. Confidence 0.7: the problem is specific and clear in the quotes, and RBI already sets the reversal timelines (T+1 for transfers, T+5 for merchant payments) that we can show. Effort 2: mostly UI plus existing transaction-status and reconciliation data.
- **Fee transparency.** Confidence 0.8 because fees are PhonePe's clearest gap against competitors (2 to 5 times the share) and the tagger is most precise on this theme (74%). Effort 1: copy and UI. Impact is only 2 because transparency reduces anger but does not remove the fee; removing it is a revenue decision outside this squad.
- **Stability.** It has the largest reach, but confidence is 0.5 because the cause is unknown and spread over many symptoms. Effort 4 because fixing crashes across thousands of Android devices is open-ended.
- **Account recovery.** High impact, but blocks are often fraud or compliance decisions; we need to understand the policy before promising a fix.

## Is the ranking robust?

- Stability only overtakes the tracker if its effort drops to 2 person-months **and** confidence rises above 0.65. Neither is likely without root-cause data.
- The tracker stays ahead of fee transparency as long as its confidence is at least 0.57. Below that the two swap, which is why fee transparency is the planned follow-up.
- Fee transparency could reasonably be first if the squad has under one month: it is the cheapest bet with a clear gap. It is the recommended follow-up.

## What we are saying no to (this quarter)

1. **A big stability rewrite.** Instead: add crash and "app-not-opening" telemetry per device and version for 4 weeks, then re-score.
2. **Copying competitors' cashback programmes.** Rewards are only 6.7% of PhonePe's complaints.
3. **Loans, insurance and gold fixes.** A different team's surface, and only 5% of PhonePe's complaints.

Next: [PRD for the payment status tracker](prd-payment-status-tracker.md).
