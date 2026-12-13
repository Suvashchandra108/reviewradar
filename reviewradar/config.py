"""Apps under study and the theme taxonomy used for tagging."""

APPS = {
    "PhonePe": "com.phonepe.app",
    "Google Pay": "com.google.android.apps.nbu.paisa.user",
    "Paytm": "net.one97.paytm",
}

# Theme codebook: written after reading ~300 reviews (see docs/method.md).
# One primary theme per review: the one a product team would act on first.
THEMES = {
    "payment_failure": "Payment failed, pending or stuck; money debited but not received; wrong or missing balance",
    "refund_delay": "Refund or reversal for a failed payment or cancelled booking not received",
    "rewards_cashback": "Promised cashback, rewards or referral bonus missing or worthless",
    "fees_charges": "Platform, convenience, recharge, bill or wallet-inactivity fees",
    "account_access": "Login, OTP, KYC, UPI PIN, bank linking, device verification, account blocked",
    "security_block": "Payments blocked by a security check (accessibility apps, 'device not secure')",
    "app_performance": "Crashes, won't open, slow, hangs, bugs, server down, update or install fails",
    "customer_support": "Cannot reach a human, bots or IVR loops, tickets unresolved",
    "ads_nagging": "Ads, banners, upsells, repeated prompts",
    "fraud_unauthorised_debit": "Scams, money deducted without consent, unwanted autopay",
    "financial_services": "Loans, credit cards, insurance, gold/silver, SIP, credit score, travel bookings",
    "ux_feature_request": "Confusing design, a removed feature, or a request for a new one",
    "praise_neutral": "Positive or neutral, no specific problem",
    "other_vague": "Too vague, off-topic or unclear to act on",
}
