from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import urlparse
import re

import pandas as pd
import plotly.express as px
import streamlit as st

from src.extract import extract_data
from src.transform import transform_data
from src.validate import validate_data

import os
from dotenv import load_dotenv

load_dotenv()
API_URL = os.getenv("API_URL")
DATA_FILE = Path(__file__).resolve().parent / "data" / "universities_cleaned.csv"
RAW_DATA_FILE = Path(__file__).resolve().parent / "data" / "universities_raw.csv"

st.set_page_config(
    page_title="International University Explorer",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

COLORS = {
    "navy": "#14213D",
    "blue": "#2563EB",
    "cyan": "#06B6D4",
    "purple": "#7C3AED",
    "green": "#059669",
    "orange": "#F59E0B",
    "red": "#EF4444",
    "background": "#F4F7FB",
    "text": "#172033",
    "muted": "#64748B"
}

CHART_COLORS = ["#2563EB", "#06B6D4", "#7C3AED", "#F59E0B"]


st.markdown("""
<style>
    .stApp {
        background: #F4F7FB;
        color: #172033;
    }
    [data-testid="stHeader"] {
        background: rgba(244, 247, 251, 0.92);
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #14213D 0%, #1E3A5F 100%);
    }
    [data-testid="stSidebar"] * {
        color: #F8FAFC !important;
    }
    [data-testid="stSidebar"] input,
    [data-testid="stSidebar"] [data-baseweb="select"] > div {
        color: #172033 !important;
        background: #FFFFFF !important;
    }
    .hero {
        padding: 30px 34px;
        border-radius: 20px;
        color: white;
        background: linear-gradient(115deg, #14213D 0%, #1D4ED8 62%, #06B6D4 100%);
        margin: 4px 0 24px 0;
        box-shadow: 0 12px 30px rgba(30, 64, 175, 0.16);
    }
    .hero h1 {
        color: white;
        font-size: 2.15rem;
        font-weight: 800;
        margin: 0 0 8px 0;
        letter-spacing: -0.7px;
    }
    .hero p {
        color: #E0F2FE;
        font-size: 1rem;
        margin: 0;
    }
    .section-title {
        color: #14213D;
        font-size: 1.35rem;
        font-weight: 750;
        margin: 8px 0 14px 0;
    }
    div[data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #E5EAF2;
        border-radius: 16px;
        padding: 17px 18px;
        box-shadow: 0 5px 18px rgba(15, 23, 42, 0.045);
    }
    div[data-testid="stMetricLabel"] {
        color: #64748B;
        font-weight: 600;
    }
    div[data-testid="stMetricValue"] {
        color: #14213D;
        font-weight: 800;
    }
    div[data-testid="stPlotlyChart"] {
        background: #FFFFFF;
        border: 1px solid #E5EAF2;
        border-radius: 16px;
        padding: 10px 10px 2px 10px;
        box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
    }
    div[data-testid="stDataFrame"] {
        background: #FFFFFF;
        border: 1px solid #E5EAF2;
        border-radius: 14px;
        overflow: hidden;
    }
    .info-note {
        background: #EAF2FF;
        border-left: 4px solid #2563EB;
        padding: 12px 16px;
        border-radius: 8px;
        color: #1E3A8A;
        font-size: 0.9rem;
        margin: 12px 0;
    }
    
.footer {
    margin-top: 35px;
    background: linear-gradient(110deg, #071A35, #123B76);
    border-radius: 18px;
    padding: 22px 18px 16px 18px;
    border-top: 3px solid #168BFF;
    box-shadow: 0 8px 22px rgba(15, 40, 80, 0.16);
}

.footer-title {
    color: white;
    text-align: center;
    font-size: 14px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 15px;
}

.team-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 5px;
}

.team-member {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 12px 8px;
    border-right: 1px solid rgba(255,255,255,0.22);
}

.member-avatar {
    width: 40px;
    height: 40px;
    min-width: 40px;
    border-radius: 12px;
    background: linear-gradient(135deg, #367BFF, #7954C8);
    color: white;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 800;
}

.member-name {
    color: white;
    font-size: 12px;
    font-weight: 700;
}

.member-info {
    color: #C8D8F2;
    font-size: 10px;
    margin-top: 5px;
}

.footer-university {
    color: white;
    text-align: center;
    border-top: 1px solid rgba(255,255,255,0.2);
    padding-top: 14px;
    margin-top: 12px;
    font-size: 13px;
}

.footer-course {
    color: white;
    text-align: center;
    margin-top: 12px;
    font-size: 12px;
}

.footer-course span {
    color: #C8D8F2;
    margin-left: 8px;
}

@media (max-width: 850px) {
    .team-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}

@media (max-width: 520px) {
    .team-grid {
        grid-template-columns: 1fr;
    }

    .team-member {
        border-right: none;
        border-bottom: 1px solid rgba(255,255,255,0.15);
    }
}

    div[data-testid="stTabs"] {
        background: #FFFFFF;
        padding: 9px 10px 0 10px;
        border: 1px solid #E2E8F0;
        border-radius: 16px;
        box-shadow: 0 6px 20px rgba(15, 23, 42, 0.055);
        margin: 8px 0 22px 0;
    }
    div[data-testid="stTabs"] [role="tablist"] {
        gap: 10px;
        border-bottom: 1px solid #E8EEF6;
        padding: 2px 5px 10px 5px;
    }
    div[data-testid="stTabs"] button[role="tab"] {
        background: #F1F5F9;
        border: 1px solid #E2E8F0;
        border-radius: 10px;
        color: #475569;
        padding: 11px 17px;
        font-weight: 700;
        transition: all 0.2s ease;
    }
    div[data-testid="stTabs"] button[role="tab"]:hover {
        background: #E0F2FE;
        color: #1D4ED8;
        border-color: #BAE6FD;
    }
    div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
        color: #FFFFFF;
        background: linear-gradient(110deg, #1D4ED8, #0891B2);
        border-color: transparent;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.22);
    }
    div[data-testid="stTabs"] button[role="tab"] p {
        color: inherit;
        font-weight: 700;
    }
    div[data-testid="stTabs"] [data-testid="stTabContent"] {
        padding: 20px 8px 12px 8px;
    }
    .stDownloadButton button {
        background: #2563EB;
        color: white;
        border: 0;
        border-radius: 9px;
        font-weight: 650;
    }
    .stDownloadButton button:hover {
        background: #1D4ED8;
        color: white;
    }
</style>
""", unsafe_allow_html=True)


def get_live_data():
    # Runs once per page load, not on every filter or search
    if "live" not in st.session_state:
        with st.spinner("Fetching the latest university data..."):
            records = extract_data()
            if len({r.get("country") for r in records}) == 4:
                clean, _, _ = validate_data(transform_data(records)[0])
                now = datetime.now(timezone.utc).strftime("%d %b %Y, %H:%M UTC")
                st.session_state.live = (pd.DataFrame(records), clean, f"Live data fetched {now}")
            elif DATA_FILE.exists() and RAW_DATA_FILE.exists():
                st.session_state.live = (
                    pd.read_csv(RAW_DATA_FILE).fillna(""),
                    pd.read_csv(DATA_FILE).fillna(""),
                    "API unavailable or incomplete: showing saved data",
                )
            else:
                st.error("The API is unavailable and there is no saved data.")
                st.stop()
    return st.session_state.live


def load_raw_data():
    return get_live_data()[0]


def get_pipeline_stats(clean_records):
    raw_df = load_raw_data()

    if raw_df.empty:
        return None

    raw_records = len(raw_df)
    duplicates = 0

    if {"name", "country"}.issubset(raw_df.columns):
        duplicates = int(
            raw_df.duplicated(subset=["name", "country"]).sum()
        )

    invalid = max(raw_records - duplicates - clean_records, 0)

    return {
        "raw": raw_records,
        "duplicates": duplicates,
        "invalid": invalid,
        "clean": clean_records
    }

def first_website(value):
    if pd.isna(value):
        return ""

    value = str(value).strip()

    if not value:
        return ""

    value = value.replace("[", " ").replace("]", " ")
    value = value.replace("'", " ").replace('"', " ")

    matches = re.findall(
        r"(?:https?://|www\.)[^\s,;]+",
        value,
        flags=re.IGNORECASE
    )

    if not matches:
        parts = re.split(r"[;,\s]+", value)
        matches = [part for part in parts if "." in part and "/" not in part[:1]]

    for website in matches:
        website = website.strip().rstrip(".,);]}")

        if not website.startswith(("http://", "https://")):
            website = "https://" + website

        parsed = urlparse(website)

        if parsed.netloc and "." in parsed.netloc:
            return website

    return ""


def style_chart(figure, title):
    figure.update_layout(
        title={
            "text": title,
            "x": 0.02,
            "xanchor": "left",
            "font": {"size": 17, "color": COLORS["navy"]}
        },
        font={"family": "Arial, sans-serif", "color": COLORS["text"], "size": 12},
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        margin={"l": 20, "r": 20, "t": 65, "b": 25},
        legend={
            "orientation": "h",
            "yanchor": "bottom",
            "y": 1.02,
            "xanchor": "right",
            "x": 1
        },
        hoverlabel={
            "bgcolor": "#14213D",
            "font": {"color": "#FFFFFF"}
        }
    )
    figure.update_xaxes(
        showgrid=False,
        linecolor="#E2E8F0",
        tickfont={"color": "#475569"}
    )
    figure.update_yaxes(
        showgrid=True,
        gridcolor="#EAF0F6",
        zeroline=False,
        tickfont={"color": "#475569"}
    )
    return figure


st.markdown("""
<div class="hero">
    <h1>🎓 International University Explorer</h1>
    <p>Explore university directory information from Pakistan, China, the United Kingdom, and Germany.</p>
</div>
""", unsafe_allow_html=True)

_, clean_df, data_status = get_live_data()
df = clean_df.copy()
st.caption(data_status)

if df.empty:
    st.warning("No university records are available.")
    st.stop()

required_columns = ["name", "country", "web_pages", "domains"]
for column in required_columns:
    if column not in df.columns:
        df[column] = ""

df["website_link"] = df["web_pages"].apply(first_website)
df["website_available"] = df["website_link"].ne("")
df["domain_available"] = df["domains"].astype(str).str.strip().ne("")

total = len(df)
countries_count = df["country"].nunique()
with_websites = int(df["website_available"].sum())
without_websites = total - with_websites
with_domains = int(df["domain_available"].sum())
without_domains = total - with_domains

with st.sidebar:
    st.markdown("## Explore data")
    st.caption("Filter the university directory")
    country_options = ["All countries"] + sorted(df["country"].dropna().unique().tolist())
    selected_country = st.selectbox("Country", country_options)
    search_text = st.text_input("University name", placeholder="Search by name...")
    st.divider()
    st.markdown("### Dataset")
    st.write(f"**{total:,}** university records")
    st.write(f"**{countries_count}** countries")
    st.caption("Source: HipoLabs Universities API")

st.markdown('<div class="section-title">Dashboard overview</div>', unsafe_allow_html=True)

m1, m2, m3, m4 = st.columns(4)
m1.metric("University records", f"{total:,}", help="Total records in the cleaned dataset.")
m2.metric("Countries", f"{countries_count}", help="Number of countries represented.")
m3.metric("Website links", f"{with_websites:,}", help="Records with at least one website URL.")
m4.metric("No website link", f"{without_websites:,}", help="Records without a website URL.")

tab_overview, tab_explorer, tab_quality = st.tabs(
    ["📊 Overview & Analysis", "🔎 University Explorer", "🧾 Data Quality"]
)

country_counts = (
    df.groupby("country")
    .size()
    .reset_index(name="University records")
    .sort_values("University records", ascending=False)
)

with tab_overview:
    st.markdown('<div class="section-title">Country analysis</div>', unsafe_allow_html=True)
    left, right = st.columns([1.25, 1])

    with left:
        figure = px.bar(
            country_counts,
            x="country",
            y="University records",
            color="country",
            text="University records",
            color_discrete_sequence=CHART_COLORS
        )
        figure.update_traces(
            textposition="outside",
            marker_line_width=0,
            hovertemplate="<b>%{x}</b><br>Records: %{y:,}<extra></extra>"
        )
        figure = style_chart(figure, "University records by country")
        figure.update_layout(showlegend=False, xaxis_title="", yaxis_title="Number of records")
        st.plotly_chart(figure, use_container_width=True)

    with right:
        figure = px.pie(
            country_counts,
            names="country",
            values="University records",
            hole=0.58,
            color_discrete_sequence=CHART_COLORS
        )
        figure.update_traces(
            textposition="inside",
            textinfo="percent",
            marker={"line": {"color": "#FFFFFF", "width": 3}},
            hovertemplate="<b>%{label}</b><br>Records: %{value:,}<br>Share: %{percent}<extra></extra>"
        )
        figure = style_chart(figure, "Share of university records")
        figure.update_layout(
            showlegend=True,
            legend={"orientation": "h", "y": -0.12, "x": 0.05}
        )
        st.plotly_chart(figure, use_container_width=True)

    st.markdown('<div class="section-title">Country summary</div>', unsafe_allow_html=True)
    summary = country_counts.rename(columns={"country": "Country"})
    st.dataframe(summary, use_container_width=True, hide_index=True)

with tab_explorer:
    st.markdown('<div class="section-title">Find a university</div>', unsafe_allow_html=True)

    filtered_df = df.copy()
    if selected_country != "All countries":
        filtered_df = filtered_df[filtered_df["country"] == selected_country]

    if search_text.strip():
        filtered_df = filtered_df[
            filtered_df["name"].astype(str).str.contains(
                search_text.strip(), case=False, na=False
            )
        ]

    st.caption(f"{len(filtered_df):,} matching universities")

    display_df = filtered_df[["name", "country", "website_link", "domains"]].copy()
    display_df.columns = ["University", "Country", "University website", "Domain"]

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True,
        height=520,
        column_config={
            "University": st.column_config.TextColumn("University", width="large"),
            "Country": st.column_config.TextColumn("Country", width="medium"),
            "University website": st.column_config.LinkColumn(
                "University website",
                help="Select Visit website to open the university website.",
                display_text="Visit website",
                width="medium"
            ),
            "Domain": st.column_config.TextColumn("Domain", width="medium")
        }
    )

    st.markdown(
        '<div class="info-note">Website links are taken from the API. A link may be outdated or unavailable; the dashboard does not independently verify university websites.</div>',
        unsafe_allow_html=True
    )

    download_df = filtered_df[["name", "country", "web_pages", "domains"]].copy()
    csv_data = download_df.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        "⬇️ Download filtered universities",
        data=csv_data,
        file_name="universities_filtered.csv",
        mime="text/csv"
    )

with tab_quality:
    st.markdown('<div class="section-title">Dataset quality overview</div>', unsafe_allow_html=True)

    quality_left, quality_right = st.columns(2)

    with quality_left:
        website_df = pd.DataFrame({
            "Website information": ["Available", "Missing"],
            "Records": [with_websites, without_websites]
        })
        figure = px.bar(
            website_df,
            x="Website information",
            y="Records",
            color="Website information",
            text="Records",
            color_discrete_map={"Available": COLORS["green"], "Missing": COLORS["red"]}
        )
        figure.update_traces(
            textposition="outside",
            marker_line_width=0,
            hovertemplate="%{x}<br>Records: %{y:,}<extra></extra>"
        )
        figure = style_chart(figure, "Website information")
        figure.update_layout(showlegend=False, xaxis_title="", yaxis_title="Records")
        st.plotly_chart(figure, use_container_width=True)

    with quality_right:
        domain_df = pd.DataFrame({
            "Domain information": ["Available", "Missing"],
            "Records": [with_domains, without_domains]
        })
        figure = px.bar(
            domain_df,
            x="Domain information",
            y="Records",
            color="Domain information",
            text="Records",
            color_discrete_map={"Available": COLORS["blue"], "Missing": COLORS["orange"]}
        )
        figure.update_traces(
            textposition="outside",
            marker_line_width=0,
            hovertemplate="%{x}<br>Records: %{y:,}<extra></extra>"
        )
        figure = style_chart(figure, "Domain information")
        figure.update_layout(showlegend=False, xaxis_title="", yaxis_title="Records")
        st.plotly_chart(figure, use_container_width=True)

    completeness = (
        (with_websites + with_domains) / (total * 2) * 100
        if total else 0
    )
    st.metric("Website and domain field completeness", f"{completeness:.1f}%")
    st.caption(
        f"Recognized website URLs: {with_websites:,} of {total:,}. "
        "Website URLs are extracted from the original web_pages field."
    )
    st.caption(
        "This percentage measures whether website and domain fields contain information. "
        "It does not indicate that the websites are active or verified."
    )
    st.markdown(
    '<div class="section-title">ETL Pipeline Cleaning Summary</div>',
    unsafe_allow_html=True
)

    pipeline_stats = get_pipeline_stats(total)

    if pipeline_stats:
        p1, p2, p3, p4 = st.columns(4)
        p1.metric("Raw records collected", f"{pipeline_stats['raw']:,}")
        p2.metric("Duplicates removed", f"{pipeline_stats['duplicates']:,}")
        p3.metric("Invalid records rejected", f"{pipeline_stats['invalid']:,}")
        p4.metric("Clean records", f"{pipeline_stats['clean']:,}")
        st.caption(
            "Duplicates are identified by matching university names and countries. "
            "Invalid/rejected records are calculated from the remaining difference."
        )
    else:
        st.info("No raw data is available.")


st.markdown("""
<div class="footer">
<div class="footer-title">PROJECT TEAM</div>
<div class="team-grid">

<div class="team-member">
<div class="member-avatar">MA</div>
<div>
<div class="member-name">Muhammad Abdullah</div>
<div class="member-info">2025-AI-156 · Section C-M</div>
</div>
</div>

<div class="team-member">
<div class="member-avatar">MT</div>
<div>
<div class="member-name">Muhammad Talha Noor</div>
<div class="member-info">2025-AI-157 · Section C-M</div>
</div>
</div>

<div class="team-member">
<div class="member-avatar">A</div>
<div>
<div class="member-name">Abdullah</div>
<div class="member-info">2025-AI-166 · Section C-M</div>
</div>
</div>

<div class="team-member">
<div class="member-avatar">MN</div>
<div>
<div class="member-name">Muhammad Najeeb ullah</div>
<div class="member-info">2025-AI-55 · Section A-M</div>
</div>
</div>

</div>
<div class="footer-university">
<strong>BS Artificial Intelligence</strong><br>
University of Engineering and Technology, Lahore
</div>
<div class="footer-course">
<strong>Programming for AI</strong>
<span>Instructor: Shaban G.Satti</span>
</div>
</div>
""", unsafe_allow_html=True)
