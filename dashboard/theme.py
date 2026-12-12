import streamlit as st


def apply_theme():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    :root {
        --bg: #0b1020;
        --sidebar: #10172a;
        --panel: #151e33;
        --panel-hover: #1b2842;
        --border: #293653;
        --text: #f1f5f9;
        --muted: #91a0ba;
        --purple: #8b5cf6;
        --blue: #38bdf8;
        --green: #22c55e;
        --red: #f87171;
    }

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: var(--bg);
        color: var(--text);
    }

    [data-testid="stHeader"] {
        background: rgba(11,16,32,0.95);
    }

    [data-testid="stSidebar"] {
        background: var(--sidebar);
        border-right: 1px solid var(--border);
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.5rem;
    }

    [data-testid="stSidebar"] * {
        color: var(--text);
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: var(--muted);
    }

    .desent-logo {
        font-size: 31px;
        font-weight: 800;
        letter-spacing: 2px;
        color: #a78bfa;
        margin-bottom: 0;
    }

    .desent-tagline {
        color: #8492ad;
        font-size: 10px;
        letter-spacing: 2px;
        margin-top: 3px;
        margin-bottom: 25px;
    }

    .topbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 14px 18px;
        margin-bottom: 25px;
        border: 1px solid var(--border);
        border-radius: 13px;
        background: #111a2d;
    }

    .topbar-label {
        color: var(--muted);
        font-size: 12px;
    }

    .topbar-value {
        color: var(--text);
        font-size: 14px;
        font-weight: 700;
    }

    .page-heading {
        color: var(--text);
        font-size: 30px;
        font-weight: 800;
        letter-spacing: -1px;
        margin-bottom: 3px;
    }

    .page-description {
        color: var(--muted);
        font-size: 13px;
        margin-bottom: 25px;
    }

    .metric-card {
        position: relative;
        background: linear-gradient(145deg, #192541, #121b30);
        border: 1px solid var(--border);
        border-radius: 15px;
        padding: 20px;
        min-height: 140px;
        transition: 0.2s ease;
    }

    .metric-card:hover {
        border-color: #8065df;
        transform: translateY(-2px);
    }

    .metric-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
    }

    .metric-label {
        color: var(--muted);
        font-size: 12px;
        font-weight: 600;
        letter-spacing: .4px;
    }

    .metric-icon {
        display: flex;
        align-items: center;
        justify-content: center;
        width: 35px;
        height: 35px;
        border-radius: 10px;
        background: #29365a;
        font-size: 17px;
    }

    .metric-value {
        color: white;
        font-size: 30px;
        font-weight: 800;
        margin-top: 12px;
    }

    .metric-note {
        color: #8292ad;
        font-size: 11px;
        margin-top: 3px;
    }

    .section-heading {
        font-size: 17px;
        color: white;
        font-weight: 700;
        margin: 23px 0 13px 0;
    }

    .content-panel {
        background: var(--panel);
        border: 1px solid var(--border);
        border-radius: 15px;
        padding: 19px;
        margin-bottom: 15px;
    }

    .status-pill {
        display: inline-block;
        border-radius: 30px;
        padding: 5px 11px;
        font-size: 11px;
        font-weight: 700;
        background: #123c2b;
        color: #4ade80;
    }

    .stButton > button {
        border-radius: 9px;
        border: 1px solid #765ce5;
        background: linear-gradient(100deg, #7355e8, #4f65d9);
        color: white;
        font-weight: 700;
        min-height: 42px;
        transition: 0.2s ease;
    }

    .stButton > button:hover {
        border-color: #a78bfa;
        background: linear-gradient(100deg, #886af4, #647bea);
        color: white;
    }

    .stDownloadButton > button {
        border-radius: 9px;
        background: #1c2b48;
        border: 1px solid #354568;
        color: white;
        font-weight: 600;
    }

    .stTextInput input,
    .stTextArea textarea,
    .stSelectbox div[data-baseweb="select"] {
        background: #111a2d;
        color: white;
        border-color: var(--border);
        border-radius: 9px;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid var(--border);
        border-radius: 11px;
        overflow: hidden;
    }

    [data-testid="stMetric"] {
        background: var(--panel);
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 15px;
    }

    [data-testid="stMetricLabel"] {
        color: var(--muted);
    }

    hr {
        border-color: var(--border);
    }

    footer {
        visibility: hidden;
    }

    @media (max-width: 768px) {
        .page-heading {
            font-size: 24px;
        }

        .metric-value {
            font-size: 24px;
        }
    }
    </style>
    """, unsafe_allow_html=True)


def metric_card(label, value, note, icon="📊"):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-top">
            <div class="metric-label">{label}</div>
            <div class="metric-icon">{icon}</div>
        </div>
        <div class="metric-value">{value}</div>
        <div class="metric-note">{note}</div>
    </div>
    """, unsafe_allow_html=True)


def page_header(title, description):
    st.markdown(f"""
    <div class="page-heading">{title}</div>
    <div class="page-description">{description}</div>
    """, unsafe_allow_html=True)


def topbar():
    st.markdown("""
    <div class="topbar">
        <div>
            <div class="topbar-label">WORKSPACE</div>
            <div class="topbar-value">DESENT Analytics Platform</div>
        </div>
        <div style="text-align:right">
            <span class="status-pill">● SYSTEM READY</span>
        </div>
    </div>
    """, unsafe_allow_html=True)