"""Pull recent public Play Store reviews for each app in config.APPS.

Stores only what the analysis needs: review text, star rating, date, app
version and thumbs-up count. Reviewer names and avatars are dropped.
"""
import argparse
import hashlib
from pathlib import Path

import pandas as pd
from google_play_scraper import Sort, reviews

from reviewradar.config import APPS


def fetch(app_id: str, n: int, stars: int | None = None) -> list[dict]:
    out, token = [], None
    while len(out) < n:
        batch, token = reviews(app_id, lang="en", country="in", sort=Sort.NEWEST,
                               count=min(200, n - len(out)), filter_score_with=stars,
                               continuation_token=token)
        if not batch:
            break
        out.extend(batch)
        if token is None:
            break
    return out


def to_row(r: dict, app: str) -> dict:
    return {
        "id": hashlib.sha1(r["reviewId"].encode()).hexdigest()[:12],
        "app": app,
        "score": r["score"],
        "text": (r["content"] or "").replace("\n", " ").strip(),
        "date": r["at"].date().isoformat(),
        "app_version": r.get("appVersion") or "",
        "thumbs_up": r.get("thumbsUpCount", 0),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-app", type=int, default=5000,
                    help="newest reviews of any rating per app (rating mix)")
    ap.add_argument("--low-per-star", type=int, default=2500,
                    help="newest 1-, 2- and 3-star reviews per app (complaint analysis)")
    ap.add_argument("--outdir", default="data/raw")
    args = ap.parse_args()
    out = Path(args.outdir)
    out.mkdir(parents=True, exist_ok=True)

    every, low = [], []
    for app, app_id in APPS.items():
        every += [to_row(r, app) for r in fetch(app_id, args.per_app)]
        for star in (1, 2, 3):
            low += [to_row(r, app) for r in fetch(app_id, args.low_per_star, star)]
        print(app, "done")
    pd.DataFrame(every).drop_duplicates("id").to_csv(out / "reviews_all.csv", index=False)
    pd.DataFrame(low).drop_duplicates("id").to_csv(out / "reviews_low.csv", index=False)
    print(f"saved {len(every)} rating-mix rows and {len(low)} low-star rows to {out}")


if __name__ == "__main__":
    main()
