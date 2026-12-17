
import streamlit as st


def apply_terminal_theme():
    """Apply a professional mud-green quantitative trading terminal theme."""

    st.markdown(
        """
        <style>

        /* MAIN APPLICATION */
        .stApp {
            background: #344B36;
            color: #101810;
        }

        [data-testid="stHeader"] {
            background: #263B2B;
        }

        [data-testid="stSidebar"] {
            background: #DCEBDD;
            border-right: 2px solid #78977A;
        }

        [data-testid="stSidebar"] * {
            color: #111A12 !important;
        }

        /* MAIN CONTENT */
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 3rem;
            max-width: 98%;
        }

        h1, h2, h3, h4, h5 {
            color: #101810 !important;
            font-weight: 800 !important;
        }

        p, label, span, li {
            color: #18251A;
        }

        /* TERMINAL HEADER */
        .terminal-header {
            background: linear-gradient(
                110deg,
                #17251B,
                #344B36,
                #49694D
            );
            padding: 24px;
            border-radius: 14px;
            border: 1px solid #78977A;
            margin-bottom: 20px;
            box-shadow: 0 5px 18px #17251B55;
        }

        .terminal-header h1 {
            color: #E8F5E9 !important;
            margin: 0;
            font-size: 32px;
        }

        .terminal-header p {
            color: #C8E6C9 !important;
        }

        /* METRIC CARDS */
        [data-testid="stMetric"] {
            background: #E7F3E8;
            padding: 18px;
            border-radius: 12px;
            border: 1px solid #9BB99D;
            box-shadow: 0 3px 10px #152B1740;
            transition: 0.2s ease;
        }

        [data-testid="stMetric"]:hover {
            transform: translateY(-3px);
            border-color: #16A34A;
            box-shadow: 0 5px 16px #16A34A33;
        }

        [data-testid="stMetricLabel"] {
            color: #263B2B !important;
        }

        [data-testid="stMetricValue"] {
            color: #101810 !important;
            font-weight: 800;
        }

        [data-testid="stMetricDelta"] svg {
            display: inline-block;
        }

        /* BUTTONS */
        .stButton > button,
        .stDownloadButton > button {
            background: #237A43;
            color: white !important;
            border: 1px solid #155B31;
            border-radius: 9px;
            font-weight: 700;
            padding: 10px 20px;
            transition: all 0.2s ease;
        }

        .stButton > button:hover,
        .stDownloadButton > button:hover {
            background: #14532D;
            color: white !important;
            border: 1px solid #16A34A;
            transform: translateY(-2px);
            box-shadow: 0 4px 12px #00000033;
        }

        /* INPUT FIELDS */
        [data-baseweb="select"],
        [data-baseweb="input"],
        [data-baseweb="textarea"] {
            background: #F3FAF3;
            border-radius: 8px;
        }

        [data-testid="stFileUploader"] {
            background: #E7F3E8;
            border: 2px dashed #648B68;
            padding: 15px;
            border-radius: 12px;
        }

        /* TABS */
        .stTabs [data-baseweb="tab-list"] {
            background: #203426;
            padding: 8px;
            border-radius: 10px;
            gap: 8px;
        }

        .stTabs [data-baseweb="tab"] {
            background: #DCEBDD;
            color: #101810 !important;
            border-radius: 7px;
            font-weight: 700;
        }

        .stTabs [aria-selected="true"] {
            background: #27834A !important;
            color: white !important;
        }

        /* DATA TABLES */
        [data-testid="stDataFrame"],
        [data-testid="stTable"] {
            background: #E7F3E8;
            border-radius: 10px;
            border: 1px solid #9BB99D;
        }

        /* EXPANDERS */
        [data-testid="stExpander"] {
            background: #DCEBDD;
            border: 1px solid #78977A;
            border-radius: 10px;
        }

        /* CHART CONTAINERS */
        [data-testid="stPlotlyChart"] {
            background: #E7F3E8;
            border: 1px solid #9BB99D;
            padding: 8px;
            border-radius: 12px;
        }

        /* ALERTS */
        [data-testid="stAlert"] {
            border-radius: 10px;
            font-weight: 600;
        }

        /* SECTION DIVIDERS */
        hr {
            border-color: #78977A;
        }

        /* CAPTIONS AND NOTES */
        [data-testid="stCaptionContainer"] p,
        .terminal-note {
            color: #101810 !important;
            font-weight: 600;
        }

        /* RADIO AND CHECKBOX */
        [data-testid="stRadio"] label,
        [data-testid="stCheckbox"] label {
            color: #101810 !important;
        }

        /* SCROLLBAR */
        ::-webkit-scrollbar {
            width: 9px;
        }

        ::-webkit-scrollbar-track {
            background: #263B2B;
        }

        ::-webkit-scrollbar-thumb {
            background: #78977A;
            border-radius: 8px;
        }

        </style>
        """,
        unsafe_allow_html=True
    )
