import streamlit as st

def apply_terminal_theme():
    """Muted mist/olive terminal theme with high-contrast black typography."""
    st.markdown("""
    <style>
    :root {
      --mist: #d8d8ca;
      --mist-light: #e7e6da;
      --mist-panel: #c9cbb9;
      --olive: #777b5b;
      --olive-dark: #505640;
      --ink: #171a14;
      --muted-ink: #4c5145;
      --line: #a9ad98;
      --green: #426b4c;
      --red: #98534b;
    }

    .stApp {
      background: var(--mist);
      color: var(--ink);
    }
    [data-testid="stHeader"] {
      background: rgba(216, 216, 202, 0.94);
      border-bottom: 1px solid var(--line);
    }
    [data-testid="stSidebar"] {
      background: #c5c8b6;
      border-right: 1px solid var(--line);
    }
    [data-testid="stSidebar"] > div:first-child {
      background: transparent;
    }

    /* Black, crisp headings throughout the application */
    h1, h2, h3, h4, h5, h6,
    [data-testid="stHeading"] *,
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
      color: #11140f !important;
      font-weight: 750 !important;
      letter-spacing: -0.025em;
    }
    p, label, li, .stCaption, [data-testid="stCaptionContainer"] {
      color: var(--muted-ink);
    }
    [data-testid="stMetric"] {
      background: var(--mist-light);
      border: 1px solid var(--line);
      border-radius: 9px;
      padding: 12px 14px;
      box-shadow: 0 2px 5px rgba(35, 39, 26, .06);
    }
    [data-testid="stMetricLabel"] {
      color: #414638 !important;
      font-weight: 650;
    }
    [data-testid="stMetricValue"] {
      color: #11140f !important;
      font-weight: 750;
    }

    .terminal-header {
      padding: 1.15rem 1.45rem;
      border: 1px solid #737963;
      border-radius: 10px;
      background: linear-gradient(115deg, #b9bea9 0%, #d1d2c2 58%, #c1c5b2 100%);
      box-shadow: inset 0 1px rgba(255,255,255,.35), 0 3px 10px rgba(31,35,24,.08);
      margin-bottom: 1rem;
      position: relative;
      overflow: hidden;
    }
    .terminal-header:after {
      content: "RESEARCH MODE  /  HISTORICAL DATA";
      display: block;
      color: #39412f;
      font: 700 .66rem ui-monospace, SFMono-Regular, Menlo, monospace;
      letter-spacing: .13em;
      margin-top: .85rem;
      padding-top: .55rem;
      border-top: 1px solid rgba(65,72,52,.28);
    }
    .terminal-header h1 {
      color: #10130e !important;
      font: 800 clamp(1.35rem, 3vw, 2.1rem) ui-monospace, SFMono-Regular, Menlo, monospace;
      letter-spacing: .035em;
      margin: 0 0 .3rem 0;
    }
    .terminal-header p {
      color: #30382b !important;
      font: 600 .76rem ui-monospace, SFMono-Regular, Menlo, monospace;
      letter-spacing: .07em;
      margin: .18rem 0;
    }

    div[data-testid="stVerticalBlock"] > div:has(> div[data-testid="stHorizontalBlock"]) {
      min-width: 0;
    }
    div[data-testid="stExpander"], [data-testid="stDataFrame"],
    [data-testid="stTable"] {
      border: 1px solid var(--line);
      border-radius: 8px;
      overflow: hidden;
    }
    .stButton > button[kind="primary"] {
      background: #596448;
      border: 1px solid #424c36;
      color: #fff !important;
      font-weight: 750;
      letter-spacing: .035em;
      border-radius: 7px;
    }
    .stButton > button[kind="primary"]:hover {
      background: #465239;
      border-color: #303a27;
    }
    .stButton > button:not([kind="primary"]) {
      background: #e4e4d8;
      color: #171a14 !important;
      border: 1px solid #a9ad98;
    }
    input, textarea, [data-baseweb="select"] > div {
      background-color: #eeeee4 !important;
      color: #171a14 !important;
      border-color: #9da28d !important;
    }
    [data-testid="stAlert"] {
      border-radius: 8px;
      border: 1px solid rgba(65,72,52,.25);
    }
    hr {
      border-color: #a9ad98;
    }
    code {
      color: #303d2a;
      background: #e9e9df;
    }
    </style>
    """, unsafe_allow_html=True)
