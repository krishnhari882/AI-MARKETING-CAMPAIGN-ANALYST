import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime

# ==========================================
# 1. PAGE CONFIG
# ==========================================
st.set_page_config(
    page_title="AI Marketing Analyst",
    page_icon="🩵",
    layout="wide",
    initial_sidebar_state="expanded"
)

CHART_COLORS = ["#000000", "#F472B6", "#60A5FA", "#F9A8D4", "#93C5FD"]

# ==========================================
# 2. CUSTOM THEME CSS (DARK MARKETING PATTERN + WHITE TABS + WHITE BRAND TEXT)
# ==========================================
st.markdown("""
    <style>
    /* 1. Main Dark Background with Marketing Icons SVG Pattern */
    html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        background-color: #111827 !important;
        background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180' viewBox='0 0 180 180'%3E%3Cg fill='none' stroke='%2393C5FD' stroke-width='1.5' opacity='0.14'%3E%3Crect x='20' y='35' width='8' height='25' rx='1'/%3E%3Crect x='33' y='25' width='8' height='35' rx='1'/%3E%3Crect x='46' y='15' width='8' height='45' rx='1'/%3E%3Ccircle cx='130' cy='40' r='18'/%3E%3Ccircle cx='130' cy='40' r='10'/%3E%3Ccircle cx='130' cy='40' r='3' fill='%23F9A8D4'/%3E%3Cpath d='M25 145 L45 125 L60 135 L85 110'/%3E%3Cpath d='M75 110 H85 V120'/%3E%3Cpath d='M120 115 L155 115 L143 135 V150 L132 145 V135 Z'/%3E%3C/g%3E%3C/svg%3E") !important;
        background-repeat: repeat !important;
        color: #000000 !important;
    }

    /* Top Header Bar */
    header[data-testid="stHeader"] {
        background-color: transparent !important;
    }
    header[data-testid="stHeader"] * {
        color: #FFFFFF !important;
    }

    /* 2. Sidebar - Light Blue body with Black text */
    section[data-testid="stSidebar"],
    section[data-testid="stSidebar"] > div {
        background-color: #E0F2FE !important;
    }
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] small {
        color: #000000 !important;
        font-weight: 500 !important;
    }

    /* Sidebar Dark Brand Box - Crisp White Text */
    .sidebar-brand {
        background-color: #1F2937 !important;
        padding: 18px 16px !important;
        border-radius: 10px !important;
        margin-bottom: 18px !important;
        border-left: 4px solid #93C5FD !important;
    }
    section[data-testid="stSidebar"] .sidebar-brand h2,
    section[data-testid="stSidebar"] .sidebar-brand h2 span {
        color: #FFFFFF !important;
        margin: 0 !important;
        font-size: 20px !important;
        font-weight: 700 !important;
    }
    section[data-testid="stSidebar"] .sidebar-brand p {
        color: #E2E8F0 !important;
        margin: 4px 0 0 0 !important;
        font-size: 12px !important;
    }

    /* Sidebar File Uploader */
    section[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] {
        background-color: #FFF1F2 !important;
        border: 2px dashed #F9A8D4 !important;
        border-radius: 10px !important;
        color: #000000 !important;
    }
    section[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] button {
        background-color: #F9A8D4 !important;
        color: #000000 !important;
        border: none !important;
        font-weight: 600 !important;
    }

    /* Sidebar Inputs & Multiselect */
    section[data-testid="stSidebar"] input {
        color: #000000 !important;
        background-color: #FFFFFF !important;
        border-radius: 6px !important;
    }
    section[data-testid="stSidebar"] [data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        border: 1px solid #93C5FD !important;
    }
    section[data-testid="stSidebar"] [data-baseweb="tag"] {
        background-color: #93C5FD !important;
        color: #000000 !important;
        font-weight: 600 !important;
    }
    section[data-testid="stSidebar"] [data-baseweb="tag"]:nth-child(even) {
        background-color: #F9A8D4 !important;
    }

    /* 3. Hero Banner - White Card with Marketing SVG & Black Text */
    .hero-banner {
        background: linear-gradient(90deg, #FFFFFF 0%, #FFFFFF 65%, #E0F2FE 100%);
        padding: 20px 26px;
        border-radius: 14px;
        margin-bottom: 20px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.25);
    }
    .hero-text h1 {
        color: #000000 !important;
        margin: 0;
        font-size: 30px;
        font-weight: 800;
    }
    .hero-text p {
        color: #000000 !important;
        margin: 6px 0 12px 0;
        font-size: 14px;
        font-weight: 500;
    }
    .health-pill {
        display: inline-block;
        background-color: #FBCFE8;
        color: #000000 !important;
        padding: 5px 14px;
        border-radius: 20px;
        font-size: 13px;
        font-weight: 600;
    }

    /* 4. KPI Metric Cards - White with Full Black Text */
    [data-testid="stMetric"] {
        background-color: #FFFFFF !important;
        border-radius: 12px !important;
        padding: 16px 18px !important;
        border-left: 6px solid #93C5FD !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2) !important;
    }
    div[data-testid="column"]:nth-child(even) [data-testid="stMetric"] {
        border-left: 6px solid #F9A8D4 !important;
    }
    [data-testid="stMetricLabel"] p {
        color: #000000 !important;
        font-weight: 600 !important;
        font-size: 14px !important;
    }
    [data-testid="stMetricValue"] div {
        color: #000000 !important;
        font-weight: 800 !important;
        font-size: 26px !important;
    }

    /* 5. Custom Tab Buttons - 100% Pure White & Black Text (No Red/Black) */
    .stButton > button,
    .stButton > button:hover,
    .stButton > button:focus,
    .stButton > button:active {
        background-color: #FFFFFF !important;
        color: #000000 !important;
        border: 2px solid #E2E8F0 !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
        padding: 0.6rem 1rem !important;
    }
    .stButton > button p {
        color: #000000 !important;
        font-weight: 700 !important;
    }

    /* Download Button */
    .stDownloadButton > button {
        background-color: #F9A8D4 !important;
        color: #000000 !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
        padding: 0.5rem 1.2rem !important;
    }
    .stDownloadButton > button:hover {
        background-color: #93C5FD !important;
        color: #000000 !important;
    }

    /* Info Box */
    .info-box {
        background-color: #FFFFFF;
        color: #000000;
        padding: 20px;
        border-radius: 12px;
        border-left: 6px solid #93C5FD;
        font-weight: 500;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 3. DATA ENGINE & AUTOMATED CLEANING
# ==========================================
@st.cache_data
def load_sample_data():
    np.random.seed(42)
    dates = pd.date_range(end=datetime.today().date(), periods=60)
    channels = ["Google Ads", "Meta Ads", "LinkedIn", "Email", "Organic"]
    rows = []
    for d in dates:
        for ch in channels:
            spend = np.random.uniform(500, 5000) if ch != "Organic" else np.random.uniform(50, 300)
            conversions = int(np.random.uniform(10, 120))
            revenue = spend * np.random.uniform(1.5, 5.5)
            rows.append({
                "Date": d,
                "Channel": ch,
                "Spend": round(spend, 2),
                "Revenue": round(revenue, 2),
                "Conversions": conversions
            })
    return pd.DataFrame(rows)
def clean_and_validate_data(df: pd.DataFrame):
    initial_rows = len(df)
    df = df.copy()
    df.columns = [c.strip() for c in df.columns]

    # Auto-map common column name variations (preventing duplicate target names)
    mapping_rules = {
        "Date": ["date", "day", "timestamp", "campaign date", "created at"],
        "Channel": ["channel", "platform", "source", "medium", "campaign"],
        "Spend": ["spend", "ad spend", "adspend", "cost", "amount spent", "budget", "expense"],
        "Revenue": ["revenue", "total revenue", "sales", "income", "return", "value"],
        "Conversions": ["conversions", "conversion", "orders", "purchases", "leads", "clicks"]
    }

    col_map = {}
    used_targets = set()
    for target, aliases in mapping_rules.items():
        if target in df.columns:
            used_targets.add(target)
            continue
        for alias in aliases:
            for c in df.columns:
                if c not in col_map and c.lower().replace("_", " ").strip() == alias:
                    col_map[c] = target
                    used_targets.add(target)
                    break
            if target in used_targets:
                break

    df.rename(columns=col_map, inplace=True)
    # Remove any accidental duplicate columns
    df = df.loc[:, ~df.columns.duplicated()]

    # If Date is still missing, auto-generate dates so analysis still works
    if "Date" not in df.columns:
        df["Date"] = pd.date_range(end=datetime.today().date(), periods=len(df))

    required_cols = {"Date", "Channel", "Spend", "Revenue", "Conversions"}
    missing = required_cols - set(df.columns)
    if missing:
        return None, f"Missing columns: {missing} | Your CSV columns: {list(df.columns)}"

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce").dt.normalize()
    df.dropna(subset=["Date", "Channel"], inplace=True)
    df.drop_duplicates(inplace=True)

    for col in ["Spend", "Revenue", "Conversions"]:
        df[col] = df[col].astype(str).str.replace(r"[^0-9.\-]", "", regex=True)
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0).clip(lower=0)

    health_score = round((len(df) / initial_rows) * 100, 1) if initial_rows > 0 else 100.0
    return df, {"initial": initial_rows, "cleaned": len(df), "health": health_score}

# ==========================================
# 4. SIDEBAR CONTROLS
# ==========================================
with st.sidebar:
    st.markdown("""
        <div class="sidebar-brand">
            <h2>🩵 AI Marketing Analyst</h2>
            <p>Enterprise Analytics Platform</p>
        </div>
    """, unsafe_allow_html=True)

    data_mode = st.radio(
        "Select Data Source",
        ["Upload My CSV", "Try Demo Data"],
        index=1
    )

    raw_df = None
    if data_mode == "Upload My CSV":
        uploaded_file = st.file_uploader("Upload Campaign CSV", type=["csv"])
        if uploaded_file is not None:
            raw_df = pd.read_csv(uploaded_file)
    else:
        raw_df = load_sample_data()

# ==========================================
# 5. INLINE SVG MARKETING ILLUSTRATION FOR HERO BANNER
# ==========================================
HERO_SVG = """
<svg width="240" height="105" viewBox="0 0 260 115" fill="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="195" cy="55" r="45" fill="#FCE7F3" opacity="0.8"/>
  <circle cx="115" cy="65" r="35" fill="#E0F2FE" opacity="0.9"/>
  <rect x="95" y="25" width="90" height="65" rx="8" fill="#FFFFFF" stroke="#000000" stroke-width="2"/>
  <rect x="108" y="62" width="12" height="18" rx="2" fill="#93C5FD"/>
  <rect x="126" y="50" width="12" height="30" rx="2" fill="#F9A8D4"/>
  <rect x="144" y="40" width="12" height="40" rx="2" fill="#60A5FA"/>
  <rect x="162" y="32" width="12" height="48" rx="2" fill="#F472B6"/>
  <path d="M105 55 L130 42 L150 48 L178 24" stroke="#000000" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M170 24 H178 V32" stroke="#000000" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M40 55 L75 38 V78 L40 65 Z" fill="#F9A8D4" stroke="#000000" stroke-width="2" stroke-linejoin="round"/>
  <rect x="30" y="54" width="12" height="12" rx="3" fill="#93C5FD" stroke="#000000" stroke-width="2"/>
  <path d="M45 65 L52 84 H60 L54 66" fill="#FFFFFF" stroke="#000000" stroke-width="2" stroke-linejoin="round"/>
  <circle cx="215" cy="45" r="22" fill="#FFFFFF" stroke="#000000" stroke-width="2"/>
  <circle cx="215" cy="45" r="14" fill="#F9A8D4"/>
  <circle cx="215" cy="45" r="6" fill="#000000"/>
  <path d="M215 45 L238 22" stroke="#000000" stroke-width="2.5" stroke-linecap="round"/>
  <circle cx="82" cy="24" r="3" fill="#F472B6"/>
  <circle cx="242" cy="78" r="3.5" fill="#60A5FA"/>
</svg>
"""

# ==========================================
# 6. MAIN DASHBOARD
# ==========================================
if raw_df is None:
    st.markdown(f"""
        <div class="hero-banner">
            <div class="hero-text">
                <h1>🩵 AI Marketing Analyst</h1>
                <p>Enterprise Marketing Performance, ROAS, ROI & CPA Intelligence</p>
                <span class="health-pill">Ready for CSV Upload</span>
            </div>
            <div>{HERO_SVG}</div>
        </div>
    """, unsafe_allow_html=True)
    st.markdown("""
        <div class="info-box">
            👈 இடதுபக்க சைட்பாரில் உங்க <b>Campaign CSV</b> ஃபைலை அப்லோட் பண்ணுங்க, அல்லது டெஸ்ட் பண்ணிப் பார்க்க <b>'Try Demo Data'</b> செலக்ட் பண்ணுங்க.<br><br>
            <b>தேவையான CSV Columns:</b> <code>Date</code>, <code>Channel</code>, <code>Spend</code>, <code>Revenue</code>, <code>Conversions</code>
        </div>
    """, unsafe_allow_html=True)
    st.stop()

df, status = clean_and_validate_data(raw_df)
if df is None:
    st.error(status)
    st.stop()

with st.sidebar:
    st.divider()
    st.subheader("🎛️ Filters")
    min_date, max_date = df["Date"].min().date(), df["Date"].max().date()
    date_range = st.date_input("Date Range", value=(min_date, max_date), min_value=min_date, max_value=max_date)

    all_channels = df["Channel"].unique().tolist()
    selected_channels = st.multiselect("Channels", options=all_channels, default=all_channels)

if len(date_range) == 2:
    start_d, end_d = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
    filtered_df = df[(df["Date"] >= start_d) & (df["Date"] <= end_d) & (df["Channel"].isin(selected_channels))]
else:
    filtered_df = df[df["Channel"].isin(selected_channels)]

# Hero Banner with Live Health Score
st.markdown(f"""
    <div class="hero-banner">
        <div class="hero-text">
            <h1>🩵 AI Marketing Analyst</h1>
            <p>Enterprise Marketing Performance, ROAS, ROI & CPA Intelligence</p>
            <span class="health-pill">Data Health Score: {status['health']}% &nbsp;|&nbsp; Active Records: {len(filtered_df)}</span>
        </div>
        <div>{HERO_SVG}</div>
    </div>
""", unsafe_allow_html=True)

# KPI Calculations
total_spend = filtered_df["Spend"].sum()
total_revenue = filtered_df["Revenue"].sum()
total_conversions = filtered_df["Conversions"].sum()

roas = (total_revenue / total_spend) if total_spend > 0 else 0
roi = ((total_revenue - total_spend) / total_spend * 100) if total_spend > 0 else 0
cpa = (total_spend / total_conversions) if total_conversions > 0 else 0

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Total Spend", f"${total_spend:,.0f}")
k2.metric("Total Revenue", f"${total_revenue:,.0f}")
k3.metric("ROAS", f"{roas:.2f}x")
k4.metric("ROI", f"{roi:.1f}%")
k5.metric("CPA", f"${cpa:.2f}")

st.markdown("<br>", unsafe_allow_html=True)

# Dashboard Custom White Tabs
if "active_tab" not in st.session_state:
    st.session_state.active_tab = "Performance Overview"

t1, t2, t3 = st.columns(3)
with t1:
    if st.button("📈 Performance Overview", width="stretch"):
        st.session_state.active_tab = "Performance Overview"
with t2:
    if st.button("📊 Channel Breakdown", width="stretch"):
        st.session_state.active_tab = "Channel Breakdown"
with t3:
    if st.button("🧹 Data & Export", width="stretch"):
        st.session_state.active_tab = "Data & Export"

st.markdown("<br>", unsafe_allow_html=True)

if st.session_state.active_tab == "Performance Overview":
    daily_df = filtered_df.groupby("Date")[["Spend", "Revenue"]].sum().reset_index()
    fig_trend = px.line(
        daily_df, x="Date", y=["Revenue", "Spend"],
        title="Revenue vs Spend Trend",
        color_discrete_sequence=["#000000", "#F472B6"],
        markers=True
    )
    fig_trend.update_layout(
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        font=dict(color="#000000"),
        title_font=dict(color="#000000", size=18),
        hovermode="x unified",
        legend_title_text=""
    )
    fig_trend.update_xaxes(showgrid=False, tickfont=dict(color="#000000"))
    fig_trend.update_yaxes(gridcolor="#E5E7EB", tickfont=dict(color="#000000"))
    st.plotly_chart(fig_trend, width="stretch")

elif st.session_state.active_tab == "Channel Breakdown":
    ch_df = filtered_df.groupby("Channel").agg(
        Spend=("Spend", "sum"),
        Revenue=("Revenue", "sum"),
        Conversions=("Conversions", "sum")
    ).reset_index()
    ch_df["ROAS"] = (ch_df["Revenue"] / ch_df["Spend"].replace(0, np.nan)).fillna(0).round(2)
    ch_df["CPA"] = (ch_df["Spend"] / ch_df["Conversions"].replace(0, np.nan)).fillna(0).round(2)

    c1, c2 = st.columns(2)
    with c1:
        fig_roas = px.bar(
            ch_df, x="Channel", y="ROAS", color="Channel",
            title="ROAS by Marketing Channel",
            color_discrete_sequence=CHART_COLORS
        )
        fig_roas.update_layout(
            plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
            font=dict(color="#000000"), title_font=dict(color="#000000"),
            showlegend=False
        )
        st.plotly_chart(fig_roas, width="stretch")

    with c2:
        fig_cpa = px.bar(
            ch_df, x="Channel", y="CPA", color="Channel",
            title="Cost Per Acquisition (CPA) by Channel",
            color_discrete_sequence=CHART_COLORS
        )
        fig_cpa.update_layout(
            plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
            font=dict(color="#000000"), title_font=dict(color="#000000"),
            showlegend=False
        )
        st.plotly_chart(fig_cpa, width="stretch")

elif st.session_state.active_tab == "Data & Export":
    st.markdown("<h3 style='color:#FFFFFF;'>Cleaned Enterprise Dataset</h3>", unsafe_allow_html=True)
    st.dataframe(filtered_df, width="stretch")
    csv_data = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇️ Export Cleaned Report (CSV)",
        data=csv_data,
        file_name="enterprise_marketing_report.csv",
        mime="text/csv"
    )
