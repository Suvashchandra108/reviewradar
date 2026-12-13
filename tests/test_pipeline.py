import json

import pandas as pd

from reviewradar.analyze import OPPORTUNITIES, build, rice
from reviewradar.config import THEMES
from reviewradar.tag import build_model


def test_rice_formula():
    assert rice(100, {"impact": 2, "confidence": 0.5, "effort_pm": 2}) == 50.0


def test_gold_labels_use_known_themes():
    gold = pd.read_csv("data/labels/gold_labels.csv")
    assert len(gold) >= 400
    assert set(gold.theme) <= set(THEMES)


def test_opportunity_themes_exist():
    for o in OPPORTUNITIES:
        assert set(o["themes"]) <= set(THEMES)


def test_model_learns_obvious_cases():
    gold = pd.read_csv("data/labels/gold_labels.csv")
    m = build_model().fit(gold.text, gold.theme)
    pred = m.predict(["no cashback received for my referral reward",
                      "app crashes and is not opening after update"])
    assert list(pred) == ["rewards_cashback", "app_performance"]


def test_build_ranks_by_rice():
    tagged = pd.DataFrame({
        "app": ["PhonePe"] * 3 + ["Paytm"],
        "theme": ["payment_failure", "payment_failure", "fees_charges", "rewards_cashback"],
        "score": [1, 1, 2, 1],
        "date": ["2026-11-20"] * 4,
    })
    mix = pd.DataFrame({"app": ["PhonePe", "Paytm"], "score": [1, 5]})
    out = build(tagged, mix)
    assert out["rice"][0]["name"].startswith("Payment status")
    assert out["rice"][0]["reach"] == 2
    json.dumps(out)
