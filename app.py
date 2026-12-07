import pandas as pd
import streamlit as st

import charts as ch
from components import (
    fmt_days_hours, fmt_hours_minutes, kpi_card, mini_card, mom, money, safe_mean,
)
from styles import load_css

st.set_page_config(
    page_title="Order-to-Delight Command Center", page_icon="📊", layout="wide"
)
load_css()


@st.cache_data
def load_data():
    date_cols = [
        "order_purchase_timestamp", "order_delivered_customer_date",
        "purchase_month", "delivered_month",
    ]
    return pd.read_csv("data/clean/orders_clean.csv", parse_dates=date_cols)


df = load_data()

# ======================= SIDEBAR =======================
with st.sidebar:
    st.markdown('<div class="brand">Olist Dashboard</div>', unsafe_allow_html=True)

    months = sorted(df["purchase_month"].dt.strftime("%Y-%m").unique())
    st.markdown('<div class="side-h">📅 PERIOD</div>', unsafe_allow_html=True)
    start, end = st.select_slider(
        "Date range", options=months, value=(months[0], months[-1]),
        label_visibility="collapsed",
    )

    st.markdown('<div class="side-h">📍 CUSTOMER STATE</div>', unsafe_allow_html=True)
    states = st.multiselect(
        "State", sorted(df["customer_state"].dropna().unique()),
        placeholder="All states", label_visibility="collapsed",
    )

    st.markdown('<div class="side-h">🛍️ PRODUCT CATEGORY</div>', unsafe_allow_html=True)
    cats = st.multiselect(
        "Category", sorted(df["category"].dropna().unique()),
        placeholder="All categories", label_visibility="collapsed",
    )

    # ---- apply filters ----
    f = df[
        (df["purchase_month"] >= pd.Timestamp(f"{start}-01"))
        & (df["purchase_month"] <= pd.Timestamp(f"{end}-01"))
    ]
    if states:
        f = f[f["customer_state"].isin(states)]
    if cats:
        f = f[f["category"].isin(cats)]

    st.markdown('<div class="side-h">📄 FULL ORDERS REPORT</div>', unsafe_allow_html=True)
    st.download_button(
        "⬇  Download filtered data",
        data=f.to_csv(index=False).encode("utf-8"),
        file_name="olist_filtered.csv",
        mime="text/csv",
    )

if f.empty:
    st.warning("No orders match these filters. Try widening them.")
    st.stop()

# ======================= KPI NUMBERS =======================
avg_delivery = safe_mean(f["delivery_days"])
avg_approval = safe_mean(f["approval_hours"])
rev_by_month = f.groupby("purchase_month")["revenue"].sum()
orders_by_month = f.groupby("purchase_month").size()

# ======================= LAYOUT =======================
cfg = {"displayModeBar": False}
left, right = st.columns([3.1, 1.35], gap="medium")

with left:
    k1, k2, k3 = st.columns([1.2, 1.2, 1.3], gap="medium")
    k1.markdown(
        kpi_card("Avg Delivery Time", fmt_days_hours(avg_delivery), "purple"),
        unsafe_allow_html=True,
    )
    k2.markdown(
        kpi_card("Avg Approval Time", fmt_hours_minutes(avg_approval), "teal"),
        unsafe_allow_html=True,
    )
    k3.markdown(
        mini_card("💰", "Revenue", money(f["revenue"].sum()), mom(rev_by_month), "pinkg")
        + mini_card("📦", "Orders", f"{len(f):,}", mom(orders_by_month), "tealg"),
        unsafe_allow_html=True,
    )

    st.plotly_chart(ch.created_vs_delivered(f), use_container_width=True,
                    config=cfg, key="line")

    d1, d2 = st.columns(2, gap="medium")
    d1.plotly_chart(ch.payment_donut(f), use_container_width=True,
                    config=cfg, key="pay")
    d2.plotly_chart(ch.ontime_donut(f), use_container_width=True,
                    config=cfg, key="late")

with right:
    st.plotly_chart(ch.delivery_area(f), use_container_width=True,
                    config=cfg, key="area")
    st.plotly_chart(ch.weekday_bar(f), use_container_width=True,
                    config=cfg, key="bar")