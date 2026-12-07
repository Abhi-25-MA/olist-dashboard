import streamlit as st

# Color palette (same in CSS and in the charts)
C = {
    "bg": "#10132a",
    "card": "#151a30",
    "grid": "#2a3050",
    "text": "#c7cbe0",
    "cyan": "#12e5e0",
    "blue": "#4aa8e8",
    "purple": "#b04bf0",
    "violet": "#9d6bf6",
    "pink": "#d814c8",
}

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

html, body, [class*="css"], .stMarkdown { font-family: 'Poppins', sans-serif; }

.stApp { background: #10132a; }
header[data-testid="stHeader"] { background: transparent; }
footer { visibility: hidden; }
.block-container { padding: 2rem 2.2rem 2rem 2.2rem; max-width: 100%; }

/* ---------- Sidebar ---------- */
section[data-testid="stSidebar"] {
    background: #151a30;
    border-right: 1px solid #1f2540;
}
.brand { font-size: 24px; font-weight: 600; color: #fff; margin: 6px 0 22px 0; }
.side-h {
    color: #d35ce0; font-weight: 600; font-size: 13px;
    letter-spacing: .6px; margin: 20px 0 6px 0;
}
section[data-testid="stSidebar"] .stDownloadButton button {
    background: linear-gradient(90deg, #d96cf2, #9d6bf6);
    color: #fff; border: none; border-radius: 30px;
    width: 100%; font-weight: 600; padding: 10px 0;
}

/* ---------- Chart cards ---------- */
div[data-testid="stPlotlyChart"] {
    background: #151a30;
    border-radius: 22px;
    padding: 6px;
    overflow: hidden;
}

/* ---------- Big gradient KPI cards ---------- */
.kpi {
    border-radius: 22px; padding: 22px 26px; color: #fff;
    height: 150px; position: relative; overflow: hidden;
}
.kpi.purple { background: linear-gradient(135deg, #d96cf2 0%, #9d6bf6 100%); }
.kpi.teal   { background: linear-gradient(135deg, #1de9e0 0%, #4b7fe3 100%); }
.kpi::after {
    content: ""; position: absolute; right: -40px; bottom: -50px;
    width: 160px; height: 160px; border-radius: 50%;
    background: rgba(255,255,255,.12);
}
.kpi .label { font-size: 16px; opacity: .92; }
.kpi .row { margin-top: 16px; }
.kpi .value { font-size: 48px; font-weight: 700; line-height: 1; }
.kpi .unit  { font-size: 20px; opacity: .85; margin: 0 12px 0 4px; }

/* ---------- Small stat cards ---------- */
.mini {
    background: #151a30; border-radius: 22px; padding: 10px 18px;
    display: flex; align-items: center; justify-content: space-between;
    height: 70px; margin-bottom: 10px;
}
.mini-left { display: flex; align-items: center; gap: 14px; }
.mini .icon {
    width: 46px; height: 46px; border-radius: 50%;
    display: flex; align-items: center; justify-content: center; font-size: 20px;
}
.icon.pinkg { background: linear-gradient(135deg, #f06bb0, #b06bf0); }
.icon.tealg { background: linear-gradient(135deg, #1de9e0, #4b7fe3); }
.mini-label { color: #9aa0bd; font-size: 12px; line-height: 1.2; }
.mini-value { color: #fff; font-size: 17px; font-weight: 600; line-height: 1.3; }
.badge { padding: 6px 14px; border-radius: 12px; font-size: 13px; font-weight: 500; }
.badge.up   { background: #0f4c5c; color: #2de2d0; }
.badge.down { background: #4b2a4d; color: #ff8fb1; }
</style>
"""


def load_css():
    st.markdown(CSS, unsafe_allow_html=True)