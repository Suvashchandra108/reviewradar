"""Turn tagged reviews into the numbers the docs and dashboard use.

Writes data/insights.json. Run after reviewradar.tag.
"""
import json
from pathlib import Path

import pandas as pd

from reviewradar.tag import WINDOW_START

FOCUS_APP = "PhonePe"
NOT_ACTIONABLE = {"too_short", "other_vague", "praise_neutral"}

# RICE inputs. Reach is measured (focus-app low-star reviews in the 4-week window);
# Impact, Confidence and Effort are PM judgment, explained in docs/prioritization.md.
OPPORTUNITIES = [
    {"name": "Payment status tracker + auto-reversal ETA", "themes": ["payment_failure", "refund_delay"],
     "impact": 3, "confidence": 0.7, "effort_pm": 2},
    {"name": "Fee transparency before you pay", "themes": ["fees_charges"],
     "impact": 2, "confidence": 0.8, "effort_pm": 1},
    {"name": "Post-update stability programme", "themes": ["app_performance"],
     "impact": 2, "confidence": 0.5, "effort_pm": 4},
    {"name": "Self-serve account unblock and recovery", "themes": ["account_access"],
     "impact": 3, "confidence": 0.5, "effort_pm": 3},
    {"name": "Rewards that feel real", "themes": ["rewards_cashback"],
     "impact": 1, "confidence": 0.8, "effort_pm": 1},
    {"name": "Escalate to a human in 2 taps", "themes": ["customer_support"],
     "impact": 2, "confidence": 0.6, "effort_pm": 2},
]


def rice(reach: int, o: dict) -> float:
    return round(reach * o["impact"] * o["confidence"] / o["effort_pm"], 1)


def build(tagged: pd.DataFrame, rating_mix: pd.DataFrame) -> dict:
    act = tagged[~tagged.theme.isin(NOT_ACTIONABLE)]
    share = pd.crosstab(act.theme, act.app, normalize="columns").round(4)
    counts = pd.crosstab(act.theme, act.app)
    mix = rating_mix.groupby("app").score.value_counts(normalize=True).unstack().round(4)
    focus = act[act.app == FOCUS_APP]
    ranked = []
    for o in OPPORTUNITIES:
        reach = int(focus.theme.isin(o["themes"]).sum())
        ranked.append({**o, "reach": reach, "rice": rice(reach, o)})
    ranked.sort(key=lambda o: o["rice"], reverse=True)
    weekly = (act.assign(week=pd.to_datetime(act.date).dt.to_period("W-SAT").dt.start_time.dt.date.astype(str))
                 .groupby(["app", "week", "theme"]).size().rename("n").reset_index())
    return {
        "window": {"start": WINDOW_START, "end": str(tagged.date.max())},
        "focus_app": FOCUS_APP,
        "low_star_reviews": tagged.app.value_counts().to_dict(),
        "actionable_reviews": act.app.value_counts().to_dict(),
        "rating_mix": {app: {str(k): v for k, v in row.items()} for app, row in mix.iterrows()},
        "theme_share": {t: row.to_dict() for t, row in share.iterrows()},
        "theme_counts": {t: {k: int(v) for k, v in row.items()} for t, row in counts.iterrows()},
        "avg_stars_by_theme": act.groupby("theme").score.mean().round(2).to_dict(),
        "rice": ranked,
        "weekly": weekly.to_dict(orient="records"),
    }


def main() -> None:
    tagged = pd.read_csv("data/tagged_reviews.csv")
    mix = pd.read_csv("data/raw/reviews_all.csv")
    out = build(tagged, mix)
    Path("data/insights.json").write_text(json.dumps(out, indent=2))
    for o in out["rice"]:
        print(f'{o["rice"]:>7}  reach={o["reach"]:<4} {o["name"]}')


if __name__ == "__main__":
    main()
