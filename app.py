"""ReviewRadar dashboard: streamlit run app.py"""
import json

import pandas as pd
import plotly.express as px
import streamlit as st

from reviewradar.analyze import NOT_ACTIONABLE, OPPORTUNITIES, rice

st.set_page_config(page_title="ReviewRadar", layout="wide")

LABELS = {
    "payment_failure": "Payment failed / balance wrong", "refund_delay": "Refund delayed",
    "rewards_cashback": "Rewards & cashback", "fees_charges": "Fees & charges",
    "account_access": "Login, KYC, account blocked", "security_block": "Blocked by security check",
    "app_performance": "Crashes, slow, won't open", "customer_support": "Can't reach support",
    "ads_nagging": "Ads & nagging", "fraud_unauthorised_debit": "Fraud / unauthorised debit",
    "financial_services": "Loans, insurance, gold, bookings", "ux_feature_request": "UX & feature requests",
}


@st.cache_data
def load():
    tagged = pd.read_csv("data/tagged_reviews.csv")
    ins = json.load(open("data/insights.json"))
    ev = json.load(open("data/tagger_eval.json"))
    return tagged, ins, ev


tagged, ins, ev = load()
act = tagged[~tagged.theme.isin(NOT_ACTIONABLE)].copy()
act["Theme"] = act.theme.map(LABELS)

st.title("ReviewRadar: what UPI app users complain about, and what to fix first")
st.caption(f"Every English 1 to 3 star Play Store review of PhonePe, Google Pay and Paytm, "
           f"{ins['window']['start']} to {ins['window']['end']} (India). Focus app: {ins['focus_app']}.")

top = ins["rice"][0]
c1, c2, c3, c4 = st.columns(4)
c1.metric("Low-star reviews analysed", f"{len(tagged):,}")
c2.metric("With an actionable theme", f"{len(act):,}")
c3.metric("PhonePe 1-star share (recent mix)", f"{ins['rating_mix']['PhonePe']['1']:.1%}",
          help="Share of 1-star among the newest 5,000 reviews of any rating")
c4.metric("Fix first (RICE)", "Payment status", f"score {top['rice']}", delta_color="off")

tab1, tab2, tab3, tab4, tab5 = st.tabs(["Themes", "Trend", "Prioritize", "Read reviews", "How accurate is this?"])

with tab1:
    share = act.groupby(["app", "Theme"]).size().rename("n").reset_index()
    share["share"] = share.n / share.groupby("app").n.transform("sum")
    order = act[act.app == ins["focus_app"]].Theme.value_counts().index.tolist()
    fig = px.bar(share, y="Theme", x="share", color="app", barmode="group", orientation="h",
                 category_orders={"Theme": order}, labels={"share": "Share of actionable low-star reviews"},
                 color_discrete_map={"PhonePe": "#5f259f", "Google Pay": "#9aa0a6", "Paytm": "#c9ccd1"})
    fig.update_layout(height=560, xaxis_tickformat=".0%", legend_title=None)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("Shares, not raw counts: Google Pay has far more reviewers, so counts would mostly measure size.")

with tab2:
    app_pick = st.selectbox("App", sorted(act.app.unique()), index=sorted(act.app.unique()).index("PhonePe"))
    themes = st.multiselect("Themes", list(LABELS.values()), default=[LABELS["payment_failure"], LABELS["app_performance"], LABELS["fees_charges"]])
    w = act[(act.app == app_pick) & act.Theme.isin(themes)].copy()
    w["week"] = pd.to_datetime(w.date).dt.to_period("W-SAT").dt.start_time
    w = w.groupby(["week", "Theme"]).size().rename("reviews").reset_index()
    st.plotly_chart(px.line(w, x="week", y="reviews", color="Theme", markers=True), use_container_width=True)
    st.caption("The last week is partial.")

with tab3:
    st.markdown("Reach is measured: PhonePe low-star reviews in the window. Impact, confidence and effort are judgment calls. Change them and watch the ranking move.")
    focus = act[act.app == ins["focus_app"]]
    ranking = st.empty()
    rows = []
    for i, o in enumerate(OPPORTUNITIES):
        with st.expander(o["name"]):
            a, b, c = st.columns(3)
            imp = a.select_slider("Impact", [0.5, 1, 2, 3], o["impact"], key=f"i{i}")
            conf = b.slider("Confidence", 0.1, 1.0, float(o["confidence"]), 0.1, key=f"c{i}")
            eff = c.number_input("Effort (person-months)", 0.5, 12.0, float(o["effort_pm"]), 0.5, key=f"e{i}")
        reach = int(focus.theme.isin(o["themes"]).sum())
        rows.append({"Opportunity": o["name"], "Reach": reach, "Impact": imp, "Confidence": conf,
                     "Effort": eff, "RICE": rice(reach, {"impact": imp, "confidence": conf, "effort_pm": eff})})
    table = pd.DataFrame(rows).sort_values("RICE", ascending=False).reset_index(drop=True)
    table.index += 1
    ranking.dataframe(table, use_container_width=True)

with tab4:
    a, b = st.columns(2)
    app_f = a.selectbox("App ", ["All"] + sorted(act.app.unique()))
    th_f = b.selectbox("Theme", list(LABELS.values()))
    view = act[act.Theme == th_f]
    if app_f != "All":
        view = view[view.app == app_f]
    st.write(f"{len(view):,} reviews")
    st.dataframe(view.sort_values("thumbs_up", ascending=False)[["app", "score", "date", "thumbs_up", "text"]].head(200),
                 use_container_width=True, hide_index=True)

with tab5:
    st.markdown(f"""
The tagger is a TF-IDF + logistic regression model trained on **{ev['n_labelled']} hand-labelled reviews**
(many are Hinglish or other Indian languages written in Latin script).

- Per-review accuracy (5-fold cross-validation): **{ev['accuracy']:.0%}** vs {ev['majority_baseline']:.0%} for always guessing the biggest theme.
- Theme **shares** are off by **{ev['share_mean_abs_error_pts']} percentage points** on average, and the
  theme ranking correlates at **{ev['rank_correlation']}** with the hand labels. Prioritization uses shares, so this is the number that matters.
- Small themes (refunds, security blocks, ads) have too few labels to trust their exact counts.
""")
    st.dataframe(pd.DataFrame(ev["per_theme"]).T.sort_values("support", ascending=False), use_container_width=True)
