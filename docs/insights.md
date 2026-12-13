# Insights: what UPI app users complain about

**Data:** every English 1, 2 and 3 star Play Store review (India) of PhonePe, Google Pay and Paytm from 15 Nov to 12 Dec 2026: **7,922 reviews**. 2,251 of them carry an actionable theme; the rest are too short ("worst app"), vague, or praise. Shares below are within each app's actionable reviews, because Google Pay has many more reviewers and raw counts would mostly measure size.

## Headline

**PhonePe's biggest fixable problem is money that leaves the account and then goes missing in the app's story.** "Payment failed / balance wrong" is 18% of PhonePe's actionable complaints, it is rising (25 reviews in the week of 15 Nov, 37 in the week of 6 Dec), and every one of them is about the user's own money.

## Theme share by app

| Theme | PhonePe | Google Pay | Paytm | Avg stars |
| --- | --- | --- | --- | --- |
| Crashes, slow, won't open | **30.2%** | 24.2% | 23.2% | 1.42 |
| Payment failed / balance wrong | **18.2%** | 17.4% | 7.2% | 1.32 |
| Login, KYC, account blocked | **12.0%** | 6.0% | 9.5% | 1.22 |
| Fees and charges | **9.8%** | 4.3% | 2.0% | 1.51 |
| Can't reach support | 7.2% | 2.4% | 7.5% | 1.11 |
| Rewards and cashback | 6.7% | **27.8%** | 20.7% | 1.59 |
| UX and feature requests | 5.2% | 10.2% | 5.0% | 1.64 |
| Loans, insurance, gold, bookings | 5.2% | 2.8% | **17.5%** | 1.13 |
| Fraud / unauthorised debit | 3.4% | 2.7% | 3.0% | 1.19 |
| Ads and nagging | 1.5% | 0.7% | 1.2% | 1.57 |

Refund delays and security-check blocks are under 3% everywhere and have too few labels to quote precisely.

## Eight findings

1. **Stability is the largest theme for every app**, and largest for PhonePe (30%). But it is diffuse: "won't open", crashes, slowness, security-app warnings and "after the update" all land here, with no single dominant cause. Two thirds of PhonePe's stability complaints come from two versions (26.11.13 and 26.10.23), which is mostly where users are, not proof of a bad release.
2. **Payment failures are about trust, not just errors.** Inside this theme, about a third mention a wrong or missing balance and about a fifth say money was debited but not received. Users don't know where their money is or when it comes back.
3. **PhonePe is 2 to 5 times more likely to be criticised for fees** (9.8% vs 4.3% and 2.0%). Of 60 PhonePe fee complaints, 27 mention recharges, 12 the "platform fee", 11 wallet inactivity charges and 9 bill payments. Users compare directly: "Use Amazon Pay without any fee."
4. **Account blocks hurt the most.** "Login, KYC, account blocked" averages 1.22 stars and is twice as common for PhonePe as for Google Pay.
5. **Rewards dominate Google Pay's and Paytm's complaints, not PhonePe's.** Users who were promised cashback ("₹130 cashback shown, nothing given") feel cheated. For PhonePe this is a smaller problem, so it should not be copied from competitors' roadmaps.
6. **Paytm's pain is in its financial products** (17.5%: loans, insurance, gold, bus and flight bookings), which matches its wider product surface.
7. **"Can't reach a human" is the lowest-rated theme (1.11 stars).** It often appears together with a payment or account problem: support is where a bad experience becomes a 1-star review.
8. **Many complaints are written in Hinglish, Hindi or other Indian languages.** Any tagging or support automation for this market must handle that; this project's tagger was trained on such reviews for that reason.

## What this means

PhonePe should fix the moment of doubt after a payment first (see [prioritization](prioritization.md) and the [PRD](prd-payment-status-tracker.md)), run a fee-transparency test next, and instrument stability before committing a large team to it.

Method, tagger accuracy and limitations: [method.md](method.md).
