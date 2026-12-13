# Method, accuracy and limitations

## Data

- Source: public Google Play reviews, fetched with the open-source [`google-play-scraper`](https://pypi.org/project/google-play-scraper/) package (language `en`, country `in`), on 13 Dec 2026.
- Two samples per app: the newest 5,000 reviews of any rating (for the rating mix) and the newest ~2,600 reviews at each of 1, 2 and 3 stars (for complaints).
- Analysis window: **15 Nov to 12 Dec 2026**. From 15 Nov onward every app × star sample is complete, so counts in the window are a full census, not a sample.
- Privacy: only review text, rating, date, app version and thumbs-up count are stored. Reviewer names and avatars are dropped and review IDs are hashed.

## Themes and labels

- The 14-theme codebook is in [`reviewradar/config.py`](../reviewradar/config.py). It was written after reading about 300 reviews.
- 450 reviews (150 per app, random) were labelled with one primary theme each: [`data/labels/gold_labels.csv`](../data/labels/gold_labels.csv). Labels were drafted with an AI assistant following the codebook and are open for review; corrections are welcome.
- When a review mentions several problems, the label is the one a product team would act on first.

## Tagger

TF-IDF (word 1-2 grams + character 3-5 grams) with logistic regression, trained on the 450 labels. Reviews under 4 words are set aside as "too short".

| Measure (5-fold cross-validation) | Value |
| --- | --- |
| Per-review accuracy | 62.7% (majority-class baseline 17.6%) |
| Macro F1 | 0.47 |
| Mean error in theme share | 1.9 percentage points |
| Rank correlation of theme sizes vs labels | 0.94 |

Per-review accuracy is modest because reviews are short, multilingual and often mention several problems. Prioritization only uses theme **shares**, which are much more accurate than single labels. Themes with fewer than 10 labels (refunds, security blocks, ads) should not be quoted precisely.

## Limitations

- Play Store reviewers are not all users: angry users and Android users are over-represented, and only English-language reviews are fetched (although many are Hinglish).
- Review counts are a proxy for reach, not a measure of it.
- Impact, confidence and effort in RICE are judgment calls; the dashboard lets you change them.
- This is an independent portfolio project, not affiliated with PhonePe, Google or Paytm.
