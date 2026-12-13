"""Theme tagger: TF-IDF + logistic regression trained on hand-labelled reviews.

Usage:
    python -m reviewradar.tag            # evaluate (5-fold CV) and tag all reviews
Outputs data/tagged_reviews.csv and data/tagger_eval.json.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import FeatureUnion, make_pipeline

WINDOW_START = "2026-11-15"  # every app x star bucket is complete from here on
MIN_WORDS = 4                # shorter reviews ("worst app") carry no theme


def build_model():
    feats = FeatureUnion([
        ("word", TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True, lowercase=True)),
        ("char", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=2, sublinear_tf=True)),
    ])
    return make_pipeline(feats, LogisticRegression(max_iter=3000, alpha=0.125, class_weight="balanced"))


def evaluate(gold: pd.DataFrame) -> dict:
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=0)
    y = gold.theme
    pred = cross_val_predict(build_model(), gold.text, y, cv=cv)
    majority = y.value_counts().iloc[0] / len(y)
    rep = classification_report(y, pred, output_dict=True, zero_division=0)
    # What prioritization needs is each theme's SHARE, not every single label.
    shares = pd.DataFrame({"gold": y.value_counts(normalize=True),
                           "predicted": pd.Series(pred).value_counts(normalize=True)}).fillna(0)
    gold_rank = shares.gold.rank(ascending=False)
    pred_rank = shares.predicted.rank(ascending=False)
    return {
        "share_mean_abs_error_pts": round(float((shares.gold - shares.predicted).abs().mean() * 100), 2),
        "top5_themes_gold": list(shares.gold.sort_values(ascending=False).index[:5]),
        "top5_themes_predicted": list(shares.predicted.sort_values(ascending=False).index[:5]),
        "rank_correlation": round(float(gold_rank.corr(pred_rank, method="spearman")), 3),
        "n_labelled": int(len(gold)),
        "accuracy": round(accuracy_score(y, pred), 3),
        "macro_f1": round(f1_score(y, pred, average="macro"), 3),
        "majority_baseline": round(float(majority), 3),
        "per_theme": {k: {"precision": round(v["precision"], 2), "recall": round(v["recall"], 2),
                          "support": int(v["support"])}
                      for k, v in rep.items() if k in set(y)},
    }


def load_window(path="data/raw/reviews_low.csv") -> pd.DataFrame:
    d = pd.read_csv(path)
    d["text"] = d.text.fillna("")
    d = d[d.date >= WINDOW_START].copy()
    d["words"] = d.text.str.split().str.len()
    return d


def main() -> None:
    gold = pd.read_csv("data/labels/gold_labels.csv")
    ev = evaluate(gold)
    print(json.dumps({k: v for k, v in ev.items() if k != "per_theme"}, indent=2))
    model = build_model().fit(gold.text, gold.theme)
    d = load_window()
    d["theme"] = "too_short"
    d["confidence"] = np.nan
    long = d.words >= MIN_WORDS
    proba = model.predict_proba(d.loc[long, "text"])
    d.loc[long, "theme"] = model.classes_[proba.argmax(1)]
    d.loc[long, "confidence"] = proba.max(1).round(3)
    # Human labels override model predictions where we have them.
    gl = gold.set_index("id").theme
    hit = d.id.isin(gl.index)
    d.loc[hit, "theme"] = d.loc[hit, "id"].map(gl)
    d.loc[hit, "confidence"] = 1.0
    d.drop(columns="words").to_csv("data/tagged_reviews.csv", index=False)
    Path("data/tagger_eval.json").write_text(json.dumps(ev, indent=2))
    print(d.theme.value_counts().to_string())


if __name__ == "__main__":
    main()
