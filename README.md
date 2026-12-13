# ReviewRadar

**Fix PhonePe's "where's my money?" moment first.** Across 7,922 recent 1 to 3 star Play Store reviews of PhonePe, Google Pay and Paytm, failed or missing payments are 18% of PhonePe's actionable complaints, they are rising week on week, and they score highest on a RICE prioritization. Fee transparency comes next: PhonePe gets 2 to 5 times more fee complaints than its rivals.

ReviewRadar is a product-management case study with working code: it turns thousands of messy, multilingual app reviews into themes, a ranked roadmap and a PRD.

![ReviewRadar dashboard: theme share by app](docs/img/dashboard-themes.png)

## How I worked

| Step | What I did | Output |
| --- | --- | --- |
| 1. Collect | Pulled every English 1 to 3 star review (India) for 3 UPI apps over 4 weeks, plus a 5,000-review rating mix per app | 38,400 reviews, no personal data kept |
| 2. Understand | Read ~300 reviews, wrote a 14-theme codebook, labelled 450 reviews | [`gold_labels.csv`](data/labels/gold_labels.csv) |
| 3. Scale | Trained a tagger on the labels and checked it: theme shares within 1.9 points of the hand labels | [method.md](docs/method.md) |
| 4. Decide | Compared themes across apps, scored 6 opportunities with RICE, tested how robust the ranking is, wrote down what we say no to | [insights.md](docs/insights.md), [prioritization.md](docs/prioritization.md) |
| 5. Spec | Wrote the PRD for the top opportunity, with metrics, guardrails, an A/B plan and risks | [PRD](docs/prd-payment-status-tracker.md) |

## Key findings

1. **Stability is the biggest theme for all three apps** (PhonePe 30%), but its causes are spread out, so the right first step is instrumentation, not a big rewrite.
2. **Payment failures are a trust problem.** Users see "failed" or "processing" and nothing else. RBI already requires reversal within T+1 (transfers) or T+5 (merchants); users are never told.
3. **Fees are PhonePe's clearest competitive gap**: 9.8% of complaints vs 4.3% (Google Pay) and 2.0% (Paytm).
4. **Rewards anger Google Pay and Paytm users, not PhonePe's.** Don't copy a competitor's roadmap.
5. **"Can't reach a human" is the lowest-rated theme** (1.11 stars average).

## Interactive dashboard

Theme comparison, weekly trends, a review reader, the tagger's accuracy, and a RICE table where you can change impact, confidence and effort and watch the ranking move.

![RICE prioritization tab](docs/img/dashboard-rice.png)

## Run it

```bash
pip install -r requirements.txt
python -m reviewradar.scrape      # fetch fresh reviews (optional; data/ is included)
python -m reviewradar.tag         # evaluate the tagger and tag reviews
python -m reviewradar.analyze     # compute shares, trends and RICE
streamlit run app.py
```

Tests: `python -m pytest -q`.

## Repo map

```
reviewradar/   scrape.py, tag.py, analyze.py, config.py (codebook)
app.py         Streamlit dashboard
data/          raw reviews, labels, tagged reviews, insights.json
docs/          insights, prioritization, PRD, method
```

Independent portfolio project using public reviews. Not affiliated with PhonePe, Google or Paytm.
