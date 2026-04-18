# ============================================================
# 🟠 DRAVIDIAN DATA MART — Complete Data Science Dashboard
# Run: streamlit run dravidian_data_mart.py
# Install: pip install streamlit pandas numpy scikit-learn scipy plotly openpyxl mlxtend reportlab
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings("ignore")

# -----------------------------------------------------------------
# PAGE CONFIG
# -----------------------------------------------------------------
st.set_page_config(
    page_title="Dravidian Data Mart",
    page_icon="🟠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------------------------------------------
# CUSTOM CSS  — Dark premium theme with orange accent
# -----------------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

/* ── Root vars ── */
:root {
    --bg:        #0d0f14;
    --surface:   #13161d;
    --card:      #1a1e28;
    --border:    #252a38;
    --orange:    #f97316;
    --orange2:   #fb923c;
    --text:      #e8eaf0;
    --muted:     #7c859e;
    --green:     #22c55e;
    --red:       #ef4444;
    --blue:      #3b82f6;
    --purple:    #a855f7;
}

/* ── Global ── */
html, body, [data-testid="stAppViewContainer"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border);
}
[data-testid="stHeader"] { background: transparent !important; }

/* ── Typography ── */
h1,h2,h3,h4 { font-family:'Syne',sans-serif; color:var(--text); }

/* ── Cards ── */
.kpi-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 20px 24px;
    margin-bottom: 12px;
    position: relative;
    overflow: hidden;
}
.kpi-card::before {
    content:'';
    position:absolute;
    top:0; left:0;
    width:4px; height:100%;
    background: var(--orange);
    border-radius:4px 0 0 4px;
}
.kpi-label { font-size:12px; color:var(--muted); text-transform:uppercase; letter-spacing:1.5px; margin-bottom:6px; }
.kpi-value { font-family:'Syne',sans-serif; font-size:28px; font-weight:800; color:var(--text); }
.kpi-delta { font-size:12px; color:var(--green); margin-top:4px; }

/* ── Section header ── */
.section-header {
    display:flex; align-items:center; gap:10px;
    padding:14px 0 10px 0;
    border-bottom: 1px solid var(--border);
    margin-bottom: 18px;
}
.section-header span { font-family:'Syne',sans-serif; font-size:18px; font-weight:700; }

/* ── Insight cards ── */
.insight-box {
    background: linear-gradient(135deg, #1a1e28 0%, #13161d 100%);
    border: 1px solid var(--border);
    border-left: 3px solid var(--orange);
    border-radius: 10px;
    padding: 14px 18px;
    margin: 8px 0;
    font-size: 14px;
}
.insight-box .icon { font-size:18px; margin-right:8px; }

/* ── Upload area ── */
.upload-zone {
    background: var(--card);
    border: 2px dashed var(--orange);
    border-radius: 16px;
    padding: 40px;
    text-align: center;
    margin: 20px 0;
}

/* ── Buttons ── */
.stButton>button {
    background: linear-gradient(135deg, var(--orange) 0%, var(--orange2) 100%) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    padding: 10px 24px !important;
    transition: all 0.2s !important;
}
.stButton>button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(249,115,22,0.35) !important;
}
.stButton>button:active { transform: translateY(0); }

/* ── Selectbox / inputs ── */
.stSelectbox>div>div, .stMultiSelect>div>div {
    background: var(--card) !important;
    border-color: var(--border) !important;
    color: var(--text) !important;
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    background: var(--surface);
    border-radius: 12px;
    padding: 4px;
    gap: 4px;
}
.stTabs [data-baseweb="tab"] {
    background: transparent;
    color: var(--muted) !important;
    border-radius: 8px;
    font-family: 'Syne', sans-serif;
    font-weight: 600;
}
.stTabs [aria-selected="true"] {
    background: var(--orange) !important;
    color: #fff !important;
}

/* ── Sidebar logo ── */
.logo-block {
    text-align: center;
    padding: 24px 12px 20px 12px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 16px;
}
.logo-emoji { font-size: 48px; }
.logo-name {
    font-family: 'Syne', sans-serif;
    font-size: 17px;
    font-weight: 800;
    color: var(--orange);
    letter-spacing: 0.5px;
    margin-top: 6px;
    line-height: 1.2;
}
.logo-sub { font-size: 11px; color: var(--muted); margin-top: 3px; }

/* ── Metric tweaks ── */
[data-testid="stMetricValue"] {
    font-family:'Syne',sans-serif !important;
    font-size: 26px !important;
    color: var(--text) !important;
}
[data-testid="stMetricLabel"] { color: var(--muted) !important; }

/* ── DataFrame ── */
[data-testid="stDataFrame"] {
    background: var(--card) !important;
    border-radius: 10px;
}

/* ── Success / warning / error ── */
.stSuccess { background: rgba(34,197,94,0.1) !important; border-color: var(--green) !important; }
.stWarning { background: rgba(249,115,22,0.1) !important; border-color: var(--orange) !important; }
.stError   { background: rgba(239,68,68,0.1) !important; border-color: var(--red) !important; }

/* ── Sidebar nav button ── */
.nav-btn {
    display:block; width:100%;
    background: transparent;
    border: 1px solid transparent;
    border-radius: 10px;
    padding: 10px 14px;
    text-align: left;
    color: var(--muted);
    font-family: 'DM Sans', sans-serif;
    font-size: 13.5px;
    cursor: pointer;
    margin-bottom: 4px;
    transition: all 0.15s;
}
.nav-btn:hover, .nav-btn.active {
    background: rgba(249,115,22,0.12);
    border-color: var(--orange);
    color: var(--orange);
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: var(--orange); }

/* ── Plotly chart bg fix ── */
.js-plotly-plot { border-radius: 12px; }
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------
# PLOTLY THEME
# -----------------------------------------------------------------
PLOTLY_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(26,30,40,0.5)",
    font=dict(family="DM Sans", color="#e8eaf0", size=12),
    title_font=dict(family="Syne", size=16, color="#e8eaf0"),
    legend=dict(bgcolor="rgba(0,0,0,0)", bordercolor="rgba(0,0,0,0)"),
    margin=dict(t=50, b=40, l=40, r=20),
    xaxis=dict(gridcolor="#252a38", linecolor="#252a38", zerolinecolor="#252a38"),
    yaxis=dict(gridcolor="#252a38", linecolor="#252a38", zerolinecolor="#252a38"),
)
ORANGE_PALETTE = ["#f97316","#fb923c","#fdba74","#3b82f6","#a855f7","#22c55e","#ef4444","#06b6d4","#eab308"]

# -----------------------------------------------------------------
# SESSION STATE
# -----------------------------------------------------------------
if "df" not in st.session_state:
    st.session_state.df = None
if "df2" not in st.session_state:
    st.session_state.df2 = None
if "page" not in st.session_state:
    st.session_state.page = "🏠 Home"

# -----------------------------------------------------------------
# HELPER: styled plotly update
# -----------------------------------------------------------------
def apply_theme(fig):
    fig.update_layout(**PLOTLY_LAYOUT)
    return fig

# -----------------------------------------------------------------
# DATA FUNCTIONS
# -----------------------------------------------------------------
def load_data(file):
    name = file.name.lower()
    if name.endswith(".csv"):
        return pd.read_csv(file)
    elif name.endswith((".xlsx", ".xls")):
        return pd.read_excel(file)
    return None

def preprocess_data(df):
    df = df.copy()
    for col in df.columns:
        if df[col].dtype == object:
            try:
                df[col] = df[col].astype(str).str.replace('%','',regex=False).str.strip()
                df[col] = pd.to_numeric(df[col])
            except:
                pass
    date_cols = [c for c in df.columns if 'date' in c.lower() or 'time' in c.lower()]
    for c in date_cols:
        try:
            df[c] = pd.to_datetime(df[c], infer_datetime_format=True, errors='coerce')
        except:
            pass
    df.fillna(0, inplace=True)
    df.columns = [c.strip() for c in df.columns]
    return df

def get_numeric(df):
    return df.select_dtypes(include=[np.number]).columns.tolist()

def get_date_cols(df):
    return [c for c in df.columns if pd.api.types.is_datetime64_any_dtype(df[c])]

def get_cat_cols(df):
    return df.select_dtypes(include=['object','category']).columns.tolist()

# -----------------------------------------------------------------
# SIDEBAR
# -----------------------------------------------------------------
with st.sidebar:
    st.markdown("""
    <div class="logo-block">
        <div class="logo-emoji">🟠</div>
        <div class="logo-name">Dravidian<br>Data Mart</div>
        <div class="logo-sub">Data Science Dashboard v1.0</div>
    </div>
    """, unsafe_allow_html=True)

    PAGES = [
        ("🏠", "Home"),
        ("📤", "Upload & Process"),
        ("📊", "KPI Dashboard"),
        ("🔍", "Smart Filters"),
        ("📈", "Statistical Analysis"),
        ("🔗", "Correlation & Covariance"),
        ("🧪", "Hypothesis Testing"),
        ("📉", "Regression & Prediction"),
        ("📊", "Visualizations"),
        ("🗺️", "Map View"),
        ("🎯", "Customer Segmentation"),
        ("🔮", "Sales Forecasting"),
        ("📊", "RFM Analysis"),
        ("⚠️", "Anomaly Detection"),
        ("📦", "Order Analysis"),
        ("🧠", "PCA Analysis"),
        ("🤖", "Auto Insights"),
        ("🛒", "Product Analysis"),
        ("🌐", "Dataset Comparison"),
        ("🔁", "Real-Time Simulation"),
        ("🧾", "Report Generator"),
        ("❓", "Query System"),
        ("📊", "3D Visualization"),
    ]

    st.markdown("### 📂 Navigation")
    for icon, name in PAGES:
        label = f"{icon} {name}"
        if st.button(label, key=f"nav_{name}", use_container_width=True):
            st.session_state.page = label

    st.markdown("---")
    st.markdown(
        "<div style='color:#7c859e;font-size:11px;text-align:center'>© 2024 Dravidian Data Mart<br>Built with ❤️ using Streamlit</div>",
        unsafe_allow_html=True
    )

# -----------------------------------------------------------------
# MAIN AREA
# -----------------------------------------------------------------
page = st.session_state.page
df = st.session_state.df

# Helper: gate on data
def require_data():
    if st.session_state.df is None:
        st.warning("⚠️ Please upload and process a dataset first! → **Upload & Process**")
        return False
    return True

# =================================================================
# HOME
# =================================================================
if "Home" in page:
    st.markdown("""
    <div style='padding:30px 0 10px 0'>
        <h1 style='font-size:46px;font-weight:800;margin:0'>
            🟠 Dravidian Data Mart
        </h1>
        <p style='color:#7c859e;font-size:17px;margin-top:8px'>
            Enterprise-grade Data Science Dashboard — Upload. Analyze. Predict. Visualize.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    features = [
        ("32+", "Analytics Features", "🔬"),
        ("8+", "ML Models", "🤖"),
        ("15+", "Chart Types", "📊"),
        ("100%", "Dravidian Made", "🟠"),
    ]
    for col, (val, label, icon) in zip([col1,col2,col3,col4], features):
        with col:
            st.markdown(f"""
            <div class='kpi-card'>
                <div style='font-size:28px'>{icon}</div>
                <div class='kpi-value'>{val}</div>
                <div class='kpi-label'>{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🗺️ Feature Map")
    cats = {
        "🟢 Core Analytics": ["Data Upload & Preprocessing","Statistical Analysis","Correlation & Covariance","Hypothesis Testing (T-test, Chi-Square)","Regression (Linear & Multiple)","Sales Prediction"],
        "🟠 ML Features": ["Customer Segmentation (KMeans)","Sales Forecasting","Anomaly Detection (Isolation Forest)","PCA Dimensionality Reduction","Z-Score Analysis","Outlier Detection (IQR)"],
        "🟣 Advanced Tools": ["RFM Analysis","Smart Filters & Search","Basket Analysis Concept","Geo Map Visualization","3D Scatter Plot","Heatmap Visualization"],
        "🔵 Business Tools": ["Auto Insight Generator","KPI Dashboard","Report Generator","Dataset Comparison","Real-Time Simulation","Invoice/PDF Generator","Query System"],
    }
    cols = st.columns(2)
    for i, (cat, items) in enumerate(cats.items()):
        with cols[i % 2]:
            st.markdown(f"**{cat}**")
            for item in items:
                st.markdown(f"<div class='insight-box'><span class='icon'>✅</span>{item}</div>", unsafe_allow_html=True)

    st.markdown("---")
    st.info("👈 Go to **Upload & Process** in the sidebar to get started!")

# =================================================================
# UPLOAD & PROCESS
# =================================================================
elif "Upload" in page:
    st.markdown("<h2>📤 Upload & Process Dataset</h2>", unsafe_allow_html=True)

    st.markdown("""
    <div class='upload-zone'>
        <div style='font-size:48px'>📂</div>
        <div style='font-family:Syne;font-size:20px;font-weight:700;margin:10px 0'>Upload Your Dataset</div>
        <div style='color:#7c859e;font-size:14px'>Supports CSV, XLSX, XLS — any size</div>
    </div>
    """, unsafe_allow_html=True)

    uploaded = st.file_uploader("Choose file", type=["csv","xlsx","xls"], label_visibility="collapsed")

    if uploaded:
        with st.spinner("⚙️ Loading data..."):
            raw = load_data(uploaded)
        if raw is not None:
            st.success(f"✅ Loaded **{len(raw):,} rows × {len(raw.columns)} columns**")
            with st.expander("👀 Raw Data Preview"):
                st.dataframe(raw.head(20), use_container_width=True)

            if st.button("🚀 Process & Submit Dataset", use_container_width=True):
                with st.spinner("🔧 Preprocessing..."):
                    processed = preprocess_data(raw)
                    st.session_state.df = processed
                st.success("✅ Dataset processed and ready! Navigate using the sidebar.")
                col1, col2, col3 = st.columns(3)
                col1.metric("Rows", f"{len(processed):,}")
                col2.metric("Columns", len(processed.columns))
                col3.metric("Numeric Cols", len(get_numeric(processed)))

                with st.expander("🔍 Processed Data Preview"):
                    st.dataframe(processed.head(30), use_container_width=True)

                with st.expander("📋 Data Types & Info"):
                    info_df = pd.DataFrame({
                        "Column": processed.columns,
                        "Type": [str(t) for t in processed.dtypes],
                        "Non-Null": processed.notnull().sum().values,
                        "Unique": [processed[c].nunique() for c in processed.columns],
                    })
                    st.dataframe(info_df, use_container_width=True)

                csv_bytes = processed.to_csv(index=False).encode()
                st.download_button("⬇️ Download Processed CSV", csv_bytes, "processed_data.csv", "text/csv")

# =================================================================
# KPI DASHBOARD
# =================================================================
elif "KPI" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    num_cols = get_numeric(df)

    st.markdown("<h2>📊 KPI Dashboard</h2>", unsafe_allow_html=True)

    money_col = next((c for c in num_cols if any(k in c.lower() for k in ["total","amount","revenue","sales","price"])), num_cols[0] if num_cols else None)
    qty_col   = next((c for c in num_cols if any(k in c.lower() for k in ["qty","quantity","count","units"])), None)
    disc_col  = next((c for c in num_cols if "discount" in c.lower()), None)

    if money_col:
        col1, col2, col3, col4 = st.columns(4)
        total  = df[money_col].sum()
        avg    = df[money_col].mean()
        orders = len(df)
        growth = df[money_col].pct_change().mean() * 100 if len(df) > 1 else 0

        col1.metric("💰 Total Revenue",   f"₹{total:,.0f}")
        col2.metric("📦 Total Orders",    f"{orders:,}")
        col3.metric("📈 Avg Order Value", f"₹{avg:,.2f}")
        col4.metric("📊 Avg Growth %",    f"{growth:.2f}%")

        if qty_col:
            col5, col6 = st.columns(2)
            col5.metric("🛍️ Total Quantity", f"{df[qty_col].sum():,.0f}")
            col6.metric("📦 Avg Quantity",   f"{df[qty_col].mean():,.1f}")

        st.markdown("---")
        st.markdown("### ⚡ Advanced KPIs")
        c1, c2, c3 = st.columns(3)
        c1.metric("🔺 Max Sale",  f"₹{df[money_col].max():,.0f}")
        c2.metric("🔻 Min Sale",  f"₹{df[money_col].min():,.0f}")
        c3.metric("📐 Std Dev",   f"₹{df[money_col].std():,.0f}")

        if disc_col:
            c4, c5, c6 = st.columns(3)
            c4.metric("🏷️ Avg Discount",    f"{df[disc_col].mean():.2f}%")
            c5.metric("🏷️ Max Discount",    f"{df[disc_col].max():.2f}%")
            c6.metric("🏷️ Total Disc Rev",  f"₹{(df[money_col]*df[disc_col]/100).sum():,.0f}")

        st.markdown("### 📊 Revenue Distribution")
        fig = px.histogram(df, x=money_col, nbins=40,
                           color_discrete_sequence=["#f97316"],
                           title="Revenue Distribution")
        apply_theme(fig)
        st.plotly_chart(fig, use_container_width=True)

        fig2 = px.box(df, y=money_col, color_discrete_sequence=["#f97316"],
                      title="Revenue Box Plot (Spread)")
        apply_theme(fig2)
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.warning("No numeric columns found.")

# =================================================================
# SMART FILTERS
# =================================================================
elif "Smart" in page or "Filter" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df

    st.markdown("<h2>🔍 Smart Filters & Search</h2>", unsafe_allow_html=True)

    cat_cols = get_cat_cols(df)
    num_cols = get_numeric(df)
    filtered_df = df.copy()

    if cat_cols:
        st.markdown("### 🗂️ Category Filters")
        cols_per_row = 3
        filter_cols = st.columns(cols_per_row)
        for i, col in enumerate(cat_cols[:9]):
            with filter_cols[i % cols_per_row]:
                opts = ["All"] + sorted(df[col].astype(str).unique().tolist())
                sel = st.selectbox(f"{col}", opts, key=f"flt_{col}")
                if sel != "All":
                    filtered_df = filtered_df[filtered_df[col].astype(str) == sel]

    if num_cols:
        st.markdown("### 🔢 Numeric Range Filters")
        money_col = next((c for c in num_cols if any(k in c.lower() for k in ["total","amount","sales"])), num_cols[0])
        mn, mx = float(df[money_col].min()), float(df[money_col].max())
        rng = st.slider(f"Filter by {money_col}", mn, mx, (mn, mx))
        filtered_df = filtered_df[(filtered_df[money_col] >= rng[0]) & (filtered_df[money_col] <= rng[1])]

    st.markdown("### 🔎 Product / Text Search")
    keyword = st.text_input("Search any column for keyword:")
    if keyword:
        mask = filtered_df.astype(str).apply(lambda col: col.str.contains(keyword, case=False)).any(axis=1)
        filtered_df = filtered_df[mask]

    st.markdown(f"### 📋 Filtered Results — **{len(filtered_df):,} rows**")
    st.dataframe(filtered_df, use_container_width=True)

    csv_bytes = filtered_df.to_csv(index=False).encode()
    st.download_button("⬇️ Download Filtered Data", csv_bytes, "filtered_data.csv", "text/csv")

# =================================================================
# STATISTICAL ANALYSIS
# =================================================================
elif "Statistical" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    num_cols = get_numeric(df)

    st.markdown("<h2>📈 Statistical Analysis</h2>", unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs(["📊 Describe", "📐 Distribution", "📉 Outliers (IQR)", "🔢 Z-Score"])

    with tab1:
        st.markdown("### Descriptive Statistics")
        st.dataframe(df.describe(), use_container_width=True)

    with tab2:
        col = st.selectbox("Select column", num_cols)
        fig = make_subplots(rows=1, cols=2, subplot_titles=["Histogram","Box Plot"])
        fig.add_trace(go.Histogram(x=df[col], name="Distribution",
                                   marker_color="#f97316", opacity=0.8), row=1, col=1)
        fig.add_trace(go.Box(y=df[col], name="Box Plot",
                             marker_color="#fb923c"), row=1, col=2)
        apply_theme(fig)
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("#### Summary")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Mean",   f"{df[col].mean():.4f}")
        c2.metric("Median", f"{df[col].median():.4f}")
        c3.metric("Std",    f"{df[col].std():.4f}")
        c4.metric("Skew",   f"{df[col].skew():.4f}")

    with tab3:
        col = st.selectbox("Column for outlier detection", num_cols, key="iqr_col")
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        outliers = df[(df[col] < (Q1 - 1.5*IQR)) | (df[col] > (Q3 + 1.5*IQR))]
        normal   = df[~df.index.isin(outliers.index)]

        st.metric("Outliers Found", f"{len(outliers):,}", f"{len(outliers)/len(df)*100:.1f}% of data")
        fig = go.Figure()
        fig.add_trace(go.Scatter(y=normal[col], mode='markers', name='Normal',
                                 marker=dict(color='#3b82f6', size=4)))
        fig.add_trace(go.Scatter(y=outliers[col], mode='markers', name='Outlier',
                                 marker=dict(color='#ef4444', size=7, symbol='x')))
        fig.update_layout(title=f"Outliers in {col}", **PLOTLY_LAYOUT)
        st.plotly_chart(fig, use_container_width=True)
        if len(outliers):
            st.dataframe(outliers, use_container_width=True)

    with tab4:
        from scipy.stats import zscore as sp_zscore
        col = st.selectbox("Column for Z-Score", num_cols, key="z_col")
        zdf = df.copy()
        zdf["Z_Score"] = sp_zscore(zdf[col])
        extreme = zdf[zdf["Z_Score"].abs() > 3]
        st.metric("Extreme Z-Score (|z|>3)", f"{len(extreme):,}")
        fig = px.histogram(zdf, x="Z_Score", nbins=50,
                           color_discrete_sequence=["#a855f7"],
                           title=f"Z-Score Distribution for {col}")
        apply_theme(fig)
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(zdf[[col,"Z_Score"]].sort_values("Z_Score", ascending=False).head(20), use_container_width=True)

# =================================================================
# CORRELATION & COVARIANCE
# =================================================================
elif "Correlation" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    num_cols = get_numeric(df)

    st.markdown("<h2>🔗 Correlation & Covariance Analysis</h2>", unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["🔗 Correlation", "📐 Covariance"])

    with tab1:
        corr = df[num_cols].corr()
        fig = px.imshow(corr, text_auto=".2f",
                        color_continuous_scale=["#3b82f6","#0d0f14","#f97316"],
                        title="Correlation Heatmap")
        apply_theme(fig)
        st.plotly_chart(fig, use_container_width=True)

        pairs = corr.unstack().sort_values(ascending=False)
        pairs = pairs[pairs < 1].drop_duplicates()
        st.markdown("#### 🏆 Top Correlated Pairs")
        st.dataframe(pairs.head(10).rename("Correlation").reset_index(), use_container_width=True)

    with tab2:
        cov = df[num_cols].cov()
        fig = px.imshow(cov, color_continuous_scale=["#3b82f6","#0d0f14","#f97316"],
                        title="Covariance Matrix")
        apply_theme(fig)
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(cov, use_container_width=True)

# =================================================================
# HYPOTHESIS TESTING
# =================================================================
elif "Hypothesis" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    num_cols = get_numeric(df)
    cat_cols = get_cat_cols(df)

    st.markdown("<h2>🧪 Hypothesis Testing</h2>", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["🔬 T-Test", "📊 Chi-Square", "📐 Z-Test"])

    with tab1:
        st.markdown("### T-Test: Compare two groups")
        if cat_cols and num_cols:
            cat_col = st.selectbox("Group-by Column", cat_cols, key="tt_cat")
            num_col = st.selectbox("Numeric Column",  num_cols, key="tt_num")
            groups = df[cat_col].unique()
            if len(groups) >= 2:
                g1 = st.selectbox("Group 1", groups, key="g1")
                g2 = st.selectbox("Group 2", [g for g in groups if g != g1], key="g2")
                if st.button("🔬 Run T-Test"):
                    from scipy.stats import ttest_ind
                    a = df[df[cat_col] == g1][num_col].dropna()
                    b = df[df[cat_col] == g2][num_col].dropna()
                    stat, pval = ttest_ind(a, b)
                    col1, col2 = st.columns(2)
                    col1.metric("T-Statistic", f"{stat:.4f}")
                    col2.metric("P-Value", f"{pval:.6f}")
                    if pval < 0.05:
                        st.success("✅ Statistically significant difference (p < 0.05)")
                    else:
                        st.warning("⚠️ No significant difference (p ≥ 0.05)")
                    fig = go.Figure()
                    fig.add_trace(go.Histogram(x=a, name=str(g1), opacity=0.7, marker_color="#f97316"))
                    fig.add_trace(go.Histogram(x=b, name=str(g2), opacity=0.7, marker_color="#3b82f6"))
                    fig.update_layout(barmode='overlay', title=f"{num_col} distribution by group", **PLOTLY_LAYOUT)
                    st.plotly_chart(fig, use_container_width=True)

    with tab2:
        st.markdown("### Chi-Square Test: Categorical independence")
        if len(cat_cols) >= 2:
            col_a = st.selectbox("Column A", cat_cols, key="chi_a")
            col_b = st.selectbox("Column B", [c for c in cat_cols if c != col_a], key="chi_b")
            if st.button("📊 Run Chi-Square"):
                from scipy.stats import chi2_contingency
                table = pd.crosstab(df[col_a], df[col_b])
                chi2, p, dof, expected = chi2_contingency(table)
                col1, col2, col3 = st.columns(3)
                col1.metric("Chi² Statistic", f"{chi2:.4f}")
                col2.metric("P-Value", f"{p:.6f}")
                col3.metric("Degrees of Freedom", dof)
                if p < 0.05:
                    st.success("✅ Variables are NOT independent (significant association)")
                else:
                    st.warning("⚠️ Variables appear independent (no significant association)")
                st.markdown("#### Contingency Table")
                st.dataframe(table, use_container_width=True)
                fig = px.imshow(table, color_continuous_scale=["#0d0f14","#f97316"],
                                title="Contingency Heatmap")
                apply_theme(fig)
                st.plotly_chart(fig, use_container_width=True)

    with tab3:
        st.markdown("### Z-Test: Test against known mean")
        if num_cols:
            col = st.selectbox("Column", num_cols, key="z_col2")
            pop_mean = st.number_input("Population Mean (H₀)", value=float(df[col].mean()))
            if st.button("📐 Run Z-Test"):
                from scipy.stats import norm
                n = len(df[col].dropna())
                sample_mean = df[col].mean()
                std_err = df[col].std() / np.sqrt(n)
                z = (sample_mean - pop_mean) / std_err
                p = 2 * (1 - norm.cdf(abs(z)))
                col1, col2, col3 = st.columns(3)
                col1.metric("Z-Statistic", f"{z:.4f}")
                col2.metric("P-Value", f"{p:.6f}")
                col3.metric("Sample Mean", f"{sample_mean:.2f}")
                if p < 0.05:
                    st.success("✅ Reject H₀: Sample mean differs significantly")
                else:
                    st.warning("⚠️ Fail to reject H₀: No significant difference")

# =================================================================
# REGRESSION & PREDICTION
# =================================================================
elif "Regression" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    num_cols = get_numeric(df)

    st.markdown("<h2>📉 Regression & Prediction</h2>", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📈 Simple Regression", "🔢 Multiple Regression", "🔮 Predict"])

    with tab1:
        if len(num_cols) >= 2:
            y_col = st.selectbox("Target (Y)", num_cols, key="sr_y")
            x_col = st.selectbox("Feature (X)", [c for c in num_cols if c != y_col], key="sr_x")
            if st.button("🚀 Run Simple Regression"):
                from sklearn.linear_model import LinearRegression
                from sklearn.metrics import r2_score, mean_squared_error
                tmp = df[[x_col, y_col]].dropna()
                X = tmp[[x_col]]
                y = tmp[y_col]
                model = LinearRegression()
                model.fit(X, y)
                pred = model.predict(X)
                r2   = r2_score(y, pred)
                rmse = np.sqrt(mean_squared_error(y, pred))
                col1, col2, col3 = st.columns(3)
                col1.metric("R² Score", f"{r2:.4f}")
                col2.metric("RMSE",     f"{rmse:.4f}")
                col3.metric("Slope",    f"{model.coef_[0]:.4f}")
                st.metric("Intercept",  f"{model.intercept_:.4f}")
                fig = px.scatter(tmp, x=x_col, y=y_col, opacity=0.6,
                                 color_discrete_sequence=["#3b82f6"],
                                 title=f"Regression: {x_col} → {y_col}")
                x_range = np.linspace(X.min().values[0], X.max().values[0], 100)
                y_range = model.predict(x_range.reshape(-1, 1))
                fig.add_trace(go.Scatter(x=x_range, y=y_range, mode='lines',
                                         name='Fit', line=dict(color='#f97316', width=3)))
                apply_theme(fig)
                st.plotly_chart(fig, use_container_width=True)

    with tab2:
        if len(num_cols) >= 3:
            y_col  = st.selectbox("Target (Y)", num_cols, key="mr_y")
            x_cols = st.multiselect("Features (X)", [c for c in num_cols if c != y_col],
                                    default=[c for c in num_cols if c != y_col][:3])
            if x_cols and st.button("🚀 Run Multiple Regression"):
                from sklearn.linear_model import LinearRegression
                from sklearn.metrics import r2_score, mean_squared_error
                tmp = df[x_cols + [y_col]].dropna()
                X = tmp[x_cols]
                y = tmp[y_col]
                model = LinearRegression()
                model.fit(X, y)
                pred = model.predict(X)
                r2   = r2_score(y, pred)
                rmse = np.sqrt(mean_squared_error(y, pred))
                col1, col2 = st.columns(2)
                col1.metric("R² Score", f"{r2:.4f}")
                col2.metric("RMSE",     f"{rmse:.4f}")
                coef_df = pd.DataFrame({"Feature": x_cols, "Coefficient": model.coef_})
                fig = px.bar(coef_df, x="Feature", y="Coefficient",
                             color_discrete_sequence=["#f97316"],
                             title="Feature Coefficients")
                apply_theme(fig)
                st.plotly_chart(fig, use_container_width=True)
                st.session_state["mr_model"]  = model
                st.session_state["mr_x_cols"] = x_cols

    with tab3:
        st.markdown("### 🔮 Real-Time Prediction")
        if "mr_model" in st.session_state:
            model  = st.session_state["mr_model"]
            x_cols = st.session_state["mr_x_cols"]
            vals   = []
            cols   = st.columns(min(len(x_cols), 4))
            for i, col in enumerate(x_cols):
                with cols[i % 4]:
                    v = st.number_input(f"{col}", value=float(df[col].mean()), key=f"pred_{col}")
                    vals.append(v)
            if st.button("🔮 Predict"):
                result = model.predict([vals])[0]
                st.success(f"🎯 Predicted Value: **{result:,.2f}**")
        else:
            st.info("Run Multiple Regression first to enable predictions.")

# =================================================================
# VISUALIZATIONS
# =================================================================
elif "Visualiz" in page and "3D" not in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    num_cols = get_numeric(df)
    cat_cols = get_cat_cols(df)

    st.markdown("<h2>📊 Visualizations</h2>", unsafe_allow_html=True)

    money_col = next((c for c in num_cols if any(k in c.lower() for k in ["total","amount","sales"])), num_cols[0] if num_cols else None)

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["🏙️ By Category","💳 Payment","📦 Products","📅 Time Series","🔥 Heatmap","🎨 Custom"])

    with tab1:
        if cat_cols and money_col:
            cat = st.selectbox("Group by", cat_cols, key="v1")
            agg = df.groupby(cat)[money_col].sum().sort_values(ascending=False).head(20)
            fig = px.bar(agg.reset_index(), x=cat, y=money_col,
                         color=money_col, color_continuous_scale=["#1a1e28","#f97316"],
                         title=f"{money_col} by {cat}")
            apply_theme(fig)
            st.plotly_chart(fig, use_container_width=True)
            fig2 = px.pie(agg.reset_index(), names=cat, values=money_col,
                          color_discrete_sequence=ORANGE_PALETTE,
                          title=f"Share by {cat}")
            apply_theme(fig2)
            st.plotly_chart(fig2, use_container_width=True)

    with tab2:
        pay_cols = [c for c in cat_cols if "pay" in c.lower() or "method" in c.lower()]
        pay_col  = pay_cols[0] if pay_cols else (cat_cols[0] if cat_cols else None)
        if pay_col and money_col:
            pay_data = df.groupby(pay_col)[money_col].sum().reset_index()
            fig = px.bar(pay_data, x=pay_col, y=money_col,
                         color=pay_col, color_discrete_sequence=ORANGE_PALETTE,
                         title="Revenue by Payment Method")
            apply_theme(fig)
            st.plotly_chart(fig, use_container_width=True)
            fig2 = px.pie(pay_data, names=pay_col, values=money_col,
                          hole=0.45, color_discrete_sequence=ORANGE_PALETTE,
                          title="Payment Method Share")
            apply_theme(fig2)
            st.plotly_chart(fig2, use_container_width=True)

    with tab3:
        prod_cols = [c for c in df.columns if "product" in c.lower() or "item" in c.lower() or "name" in c.lower()]
        prod_col  = prod_cols[0] if prod_cols else (cat_cols[0] if cat_cols else None)
        if prod_col and money_col:
            top = df.groupby(prod_col)[money_col].sum().sort_values(ascending=False).head(10)
            fig = px.bar(top.reset_index(), x=money_col, y=prod_col,
                         orientation='h', color=money_col,
                         color_continuous_scale=["#1a1e28","#f97316"],
                         title="Top 10 Products by Revenue")
            apply_theme(fig)
            st.plotly_chart(fig, use_container_width=True)

    with tab4:
        date_cols = get_date_cols(df)
        if date_cols and money_col:
            dc     = st.selectbox("Date column", date_cols)
            period = st.selectbox("Group by", ["Day","Week","Month","Quarter","Year"])
            p_map  = {"Day":"D","Week":"W","Month":"ME","Quarter":"QE","Year":"YE"}
            ts = df.set_index(dc)[money_col].resample(p_map[period]).sum()
            fig = px.area(ts.reset_index(), x=dc, y=money_col,
                          color_discrete_sequence=["#f97316"],
                          title=f"{period}ly Revenue Trend")
            apply_theme(fig)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No date columns detected for time series.")

    with tab5:
        if len(cat_cols) >= 2 and money_col:
            r = st.selectbox("Row",    cat_cols, key="hm_r")
            c = st.selectbox("Column", [x for x in cat_cols if x != r], key="hm_c")
            pivot = df.pivot_table(values=money_col, index=r, columns=c, aggfunc="sum")
            fig = px.imshow(pivot, color_continuous_scale=["#1a1e28","#f97316"],
                            title=f"Heatmap: {r} × {c}")
            apply_theme(fig)
            st.plotly_chart(fig, use_container_width=True)

    with tab6:
        st.markdown("### 🎨 Build Your Own Chart")
        chart_type = st.selectbox("Chart Type", ["Bar","Line","Scatter","Area","Box","Violin","Histogram","Funnel"])
        all_cols   = list(df.columns)
        x_c        = st.selectbox("X Axis", all_cols, key="cx")
        y_c        = st.selectbox("Y Axis", num_cols, key="cy") if num_cols else None
        color_c    = st.selectbox("Color by", ["None"] + cat_cols, key="cc")
        color_c    = None if color_c == "None" else color_c
        if y_c and st.button("📊 Generate Chart"):
            kwargs = dict(x=x_c, y=y_c, color=color_c,
                          color_discrete_sequence=ORANGE_PALETTE,
                          title=f"{chart_type}: {x_c} vs {y_c}")
            if chart_type == "Bar":
                fig = px.bar(df, **kwargs)
            elif chart_type == "Line":
                fig = px.line(df, **kwargs)
            elif chart_type == "Scatter":
                fig = px.scatter(df, **kwargs)
            elif chart_type == "Area":
                fig = px.area(df, **kwargs)
            elif chart_type == "Box":
                fig = px.box(df, x=x_c, y=y_c, color=color_c, color_discrete_sequence=ORANGE_PALETTE)
            elif chart_type == "Violin":
                fig = px.violin(df, x=x_c, y=y_c, color=color_c, color_discrete_sequence=ORANGE_PALETTE)
            elif chart_type == "Histogram":
                fig = px.histogram(df, x=x_c, color=color_c, color_discrete_sequence=ORANGE_PALETTE)
            elif chart_type == "Funnel":
                agg = df.groupby(x_c)[y_c].sum().reset_index()
                fig = px.funnel(agg, x=y_c, y=x_c)
            apply_theme(fig)
            st.plotly_chart(fig, use_container_width=True)

# =================================================================
# MAP VIEW
# =================================================================
elif "Map" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    num_cols = get_numeric(df)
    cat_cols = get_cat_cols(df)

    st.markdown("<h2>🗺️ Geographic Map View</h2>", unsafe_allow_html=True)

    CITY_COORDS = {
        "Chennai":       (13.0827,  80.2707),
        "Mumbai":        (19.0760,  72.8777),
        "Delhi":         (28.6139,  77.2090),
        "Bangalore":     (12.9716,  77.5946),
        "Bengaluru":     (12.9716,  77.5946),
        "Hyderabad":     (17.3850,  78.4867),
        "Kolkata":       (22.5726,  88.3639),
        "Pune":          (18.5204,  73.8567),
        "Ahmedabad":     (23.0225,  72.5714),
        "Coimbatore":    (11.0168,  76.9558),
        "Madurai":       ( 9.9252,  78.1198),
        "Surat":         (21.1702,  72.8311),
        "Jaipur":        (26.9124,  75.7873),
        "Lucknow":       (26.8467,  80.9462),
        "Nagpur":        (21.1458,  79.0882),
        "Patna":         (25.5941,  85.1376),
        "Indore":        (22.7196,  75.8577),
        "Bhopal":        (23.2599,  77.4126),
        "Visakhapatnam": (17.6868,  83.2185),
        "Salem":         (11.6643,  78.1460),
        "Tirunelveli":   ( 8.7139,  77.7567),
        "Vellore":       (12.9165,  79.1325),
        "Trichy":        (10.7905,  78.7047),
        "Kochi":         ( 9.9312,  76.2673),
    }

    city_col  = next((c for c in cat_cols if "city" in c.lower()), None)
    money_col = next((c for c in num_cols if any(k in c.lower() for k in ["total","amount","sales"])), num_cols[0] if num_cols else None)

    if city_col and money_col:
        city_sales = df.groupby(city_col)[money_col].sum().reset_index()
        city_sales.columns = ["City", "Revenue"]
        city_sales["lat"] = city_sales["City"].map(lambda x: CITY_COORDS.get(x, (None, None))[0])
        city_sales["lon"] = city_sales["City"].map(lambda x: CITY_COORDS.get(x, (None, None))[1])
        mapped = city_sales.dropna(subset=["lat","lon"])

        if len(mapped):
            fig = px.scatter_mapbox(
                mapped, lat="lat", lon="lon",
                size="Revenue", color="Revenue",
                hover_name="City", hover_data={"Revenue": True},
                color_continuous_scale=["#1a1e28","#f97316"],
                size_max=60, zoom=4,
                mapbox_style="carto-darkmatter",
                title="Revenue Map — Indian Cities"
            )
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", margin=dict(t=50,b=0,l=0,r=0))
            st.plotly_chart(fig, use_container_width=True)
            st.dataframe(city_sales.sort_values("Revenue", ascending=False), use_container_width=True)
        else:
            st.warning("Cities not matched to coordinates. Showing bar chart instead.")
            fig = px.bar(city_sales.sort_values("Revenue", ascending=False),
                         x="City", y="Revenue", color="Revenue",
                         color_continuous_scale=["#1a1e28","#f97316"])
            apply_theme(fig)
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No 'City' or revenue column found. Showing numeric summary.")
        if num_cols:
            st.dataframe(df[num_cols].describe(), use_container_width=True)

# =================================================================
# CUSTOMER SEGMENTATION
# =================================================================
elif "Segmentation" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    num_cols = get_numeric(df)

    st.markdown("<h2>🎯 Customer Segmentation (K-Means Clustering)</h2>", unsafe_allow_html=True)

    if len(num_cols) >= 2:
        col1 = st.selectbox("Feature 1 (e.g. Total Amount)", num_cols, key="seg1")
        col2 = st.selectbox("Feature 2 (e.g. Quantity)", [c for c in num_cols if c != col1], key="seg2")
        k    = st.slider("Number of Clusters", 2, 8, 3)

        if st.button("🎯 Run Segmentation"):
            from sklearn.cluster import KMeans
            from sklearn.preprocessing import StandardScaler
            with st.spinner("Clustering..."):
                tmp    = df[[col1, col2]].dropna()
                scaler = StandardScaler()
                scaled = scaler.fit_transform(tmp)
                km     = KMeans(n_clusters=k, random_state=42, n_init=10)
                tmp    = tmp.copy()
                tmp["Cluster"] = km.fit_predict(scaled).astype(str)

            CLUSTER_LABELS = {0:"🔴 High Spenders", 1:"🟡 Medium Spenders", 2:"🟢 Low Spenders"}
            tmp["Segment"] = tmp["Cluster"].map(lambda x: CLUSTER_LABELS.get(int(x), f"Cluster {x}"))

            fig = px.scatter(tmp, x=col1, y=col2, color="Segment",
                             color_discrete_sequence=ORANGE_PALETTE,
                             title=f"Customer Segments: {col1} vs {col2}",
                             opacity=0.75)
            fig.update_traces(marker=dict(size=8))
            apply_theme(fig)
            st.plotly_chart(fig, use_container_width=True)

            st.markdown("### 📊 Segment Summary")
            summary = tmp.groupby("Segment")[[col1, col2]].agg(["mean","count","sum"])
            st.dataframe(summary, use_container_width=True)

            fig2 = px.pie(tmp, names="Segment", color_discrete_sequence=ORANGE_PALETTE,
                          title="Segment Distribution")
            apply_theme(fig2)
            st.plotly_chart(fig2, use_container_width=True)

# =================================================================
# SALES FORECASTING
# =================================================================
elif "Forecast" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    num_cols  = get_numeric(df)
    date_cols = get_date_cols(df)

    st.markdown("<h2>🔮 Sales Forecasting</h2>", unsafe_allow_html=True)

    money_col = next((c for c in num_cols if any(k in c.lower() for k in ["total","amount","sales"])), num_cols[0] if num_cols else None)
    tab1, tab2 = st.tabs(["📈 Linear Forecast","📊 Moving Average"])

    with tab1:
        days_ahead = st.slider("Days to Forecast Ahead", 5, 90, 30)
        if money_col and st.button("🔮 Forecast"):
            from sklearn.linear_model import LinearRegression
            tmp = df.copy()
            if date_cols:
                tmp = tmp.sort_values(date_cols[0])
            tmp["Day"] = range(len(tmp))
            X = tmp[["Day"]]
            y = tmp[money_col]
            model = LinearRegression()
            model.fit(X, y)
            future_days = [[len(tmp) + i] for i in range(days_ahead)]
            future_pred = model.predict(future_days)

            hist_fig = go.Figure()
            hist_fig.add_trace(go.Scatter(x=tmp["Day"], y=y, mode='lines',
                                          name='Historical', line=dict(color='#3b82f6', width=2)))
            future_x = list(range(len(tmp), len(tmp) + days_ahead))
            hist_fig.add_trace(go.Scatter(x=future_x, y=future_pred, mode='lines+markers',
                                          name='Forecast', line=dict(color='#f97316', width=3, dash='dot')))
            hist_fig.update_layout(title=f"Sales Forecast — Next {days_ahead} Days", **PLOTLY_LAYOUT)
            st.plotly_chart(hist_fig, use_container_width=True)

            pred_df = pd.DataFrame({"Day Offset": range(1, days_ahead + 1), "Predicted Value": future_pred.round(2)})
            st.dataframe(pred_df, use_container_width=True)
            st.metric("Avg Predicted Value", f"{future_pred.mean():,.2f}")

    with tab2:
        if money_col and date_cols:
            dc     = date_cols[0]
            window = st.slider("Moving Average Window (days)", 3, 30, 7)
            ts     = df.set_index(dc)[money_col].sort_index()
            ma     = ts.rolling(window=window).mean()
            fig    = go.Figure()
            fig.add_trace(go.Scatter(x=ts.index, y=ts, mode='lines', name='Actual',
                                     line=dict(color='#3b82f6', width=1.5, dash='dot'), opacity=0.7))
            fig.add_trace(go.Scatter(x=ma.index, y=ma, mode='lines', name=f'{window}-Day MA',
                                     line=dict(color='#f97316', width=3)))
            fig.update_layout(title=f"Moving Average Trend (window={window})", **PLOTLY_LAYOUT)
            st.plotly_chart(fig, use_container_width=True)

# =================================================================
# RFM ANALYSIS
# =================================================================
elif "RFM" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    num_cols  = get_numeric(df)
    cat_cols  = get_cat_cols(df)
    date_cols = get_date_cols(df)

    st.markdown("<h2>📊 RFM Analysis — Customer Value Scoring</h2>", unsafe_allow_html=True)

    money_col = next((c for c in num_cols if any(k in c.lower() for k in ["total","amount","sales"])), num_cols[0] if num_cols else None)
    city_col  = next((c for c in cat_cols if "city" in c.lower()), cat_cols[0] if cat_cols else None)

    if date_cols and money_col and city_col:
        dc  = date_cols[0]
        tmp = df.copy()
        tmp[dc] = pd.to_datetime(tmp[dc], errors='coerce')
        max_date = tmp[dc].max()
        rfm = tmp.groupby(city_col).agg(
            Recency   = (dc,        lambda x: (max_date - x.max()).days),
            Frequency = (city_col,  "count"),
            Monetary  = (money_col, "sum")
        ).reset_index()

        for col in ["Recency","Frequency","Monetary"]:
            rfm[f"{col}_Score"] = pd.qcut(rfm[col], q=3, labels=[1,2,3], duplicates='drop').astype(int)
        rfm["RFM_Score"] = (rfm["Recency_Score"].astype(str)
                            + rfm["Frequency_Score"].astype(str)
                            + rfm["Monetary_Score"].astype(str))

        st.dataframe(rfm.sort_values("Monetary", ascending=False), use_container_width=True)

        fig = px.scatter_3d(rfm, x="Recency", y="Frequency", z="Monetary",
                            color="Monetary", size="Monetary",
                            color_continuous_scale=["#3b82f6","#f97316"],
                            hover_name=city_col, title="RFM 3D Scatter")
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#e8eaf0"))
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("RFM requires Date, Revenue, and City columns. Showing numeric data.")
        if num_cols:
            st.dataframe(df[num_cols].describe(), use_container_width=True)

# =================================================================
# ANOMALY DETECTION
# =================================================================
elif "Anomaly" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    num_cols = get_numeric(df)

    st.markdown("<h2>⚠️ Anomaly Detection (Isolation Forest)</h2>", unsafe_allow_html=True)

    if len(num_cols) >= 2:
        cols          = st.multiselect("Select features", num_cols, default=num_cols[:min(3, len(num_cols))])
        contamination = st.slider("Contamination (expected anomaly %)", 0.01, 0.3, 0.05)

        if cols and st.button("🔍 Detect Anomalies"):
            from sklearn.ensemble import IsolationForest
            with st.spinner("Running Isolation Forest..."):
                tmp = df[cols].dropna().copy()
                iso = IsolationForest(contamination=contamination, random_state=42)
                tmp["Anomaly"] = iso.fit_predict(tmp)
                tmp["Label"]   = tmp["Anomaly"].map({1:"Normal", -1:"Anomaly"})

            n_anom = (tmp["Anomaly"] == -1).sum()
            col1, col2, col3 = st.columns(3)
            col1.metric("Total Records",   f"{len(tmp):,}")
            col2.metric("Anomalies Found", f"{n_anom:,}")
            col3.metric("Anomaly Rate",    f"{n_anom/len(tmp)*100:.1f}%")

            x_ax, y_ax = cols[0], cols[1] if len(cols) > 1 else cols[0]
            fig = px.scatter(tmp, x=x_ax, y=y_ax, color="Label",
                             color_discrete_map={"Normal":"#3b82f6","Anomaly":"#ef4444"},
                             title="Anomaly Detection Results", opacity=0.7)
            apply_theme(fig)
            st.plotly_chart(fig, use_container_width=True)

            st.markdown("### 🚨 Anomalous Records")
            st.dataframe(tmp[tmp["Anomaly"] == -1], use_container_width=True)

# =================================================================
# ORDER ANALYSIS
# =================================================================
elif "Order" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    cat_cols = get_cat_cols(df)
    num_cols = get_numeric(df)

    st.markdown("<h2>📦 Order & Return Analysis</h2>", unsafe_allow_html=True)

    status_col = next((c for c in cat_cols if "status" in c.lower()), None)
    if status_col:
        vc = df[status_col].value_counts().reset_index()
        vc.columns = ["Status","Count"]
        fig = px.bar(vc, x="Status", y="Count", color="Count",
                     color_continuous_scale=["#1a1e28","#f97316"],
                     title="Order Status Breakdown")
        apply_theme(fig)
        st.plotly_chart(fig, use_container_width=True)
        fig2 = px.pie(vc, names="Status", values="Count",
                      color_discrete_sequence=ORANGE_PALETTE, hole=0.4,
                      title="Order Status Share")
        apply_theme(fig2)
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("No 'Order Status' column found — showing all category counts.")
        for c in cat_cols[:3]:
            vc = df[c].value_counts().reset_index()
            vc.columns = [c,"Count"]
            fig = px.bar(vc.head(15), x=c, y="Count",
                         color_discrete_sequence=["#f97316"], title=f"Distribution: {c}")
            apply_theme(fig)
            st.plotly_chart(fig, use_container_width=True)

# =================================================================
# PCA ANALYSIS
# =================================================================
elif "PCA" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    num_cols = get_numeric(df)

    st.markdown("<h2>🧠 PCA — Principal Component Analysis</h2>", unsafe_allow_html=True)

    if len(num_cols) >= 3:
        features = st.multiselect("Select features for PCA", num_cols,
                                  default=num_cols[:min(5, len(num_cols))])
        n_comp   = st.slider("Components", 2, min(len(features), 5) if features else 2, 2)

        if features and st.button("🧠 Run PCA"):
            from sklearn.decomposition import PCA
            from sklearn.preprocessing import StandardScaler
            with st.spinner("Computing PCA..."):
                tmp    = df[features].dropna()
                scaler = StandardScaler()
                scaled = scaler.fit_transform(tmp)
                pca    = PCA(n_components=n_comp)
                result = pca.fit_transform(scaled)

            evr = pca.explained_variance_ratio_
            col1, col2 = st.columns(2)
            col1.metric("PC1 Variance Explained", f"{evr[0]*100:.1f}%")
            col2.metric("PC2 Variance Explained", f"{evr[1]*100:.1f}%" if len(evr) > 1 else "N/A")

            pca_df = pd.DataFrame(result, columns=[f"PC{i+1}" for i in range(n_comp)])
            fig = px.scatter(pca_df, x="PC1", y="PC2",
                             color_discrete_sequence=["#f97316"],
                             title="PCA: PC1 vs PC2", opacity=0.6)
            apply_theme(fig)
            st.plotly_chart(fig, use_container_width=True)

            fig2 = px.bar(x=[f"PC{i+1}" for i in range(len(evr))],
                          y=evr * 100, color_discrete_sequence=["#3b82f6"],
                          title="Scree Plot — Explained Variance %",
                          labels={"x":"Component","y":"Variance %"})
            apply_theme(fig2)
            st.plotly_chart(fig2, use_container_width=True)

            loadings = pd.DataFrame(pca.components_.T,
                                    columns=[f"PC{i+1}" for i in range(n_comp)],
                                    index=features)
            st.markdown("### 📋 Component Loadings")
            st.dataframe(loadings.style.background_gradient(cmap="RdYlGn"), use_container_width=True)
    else:
        st.warning("Need at least 3 numeric columns for PCA.")

# =================================================================
# AUTO INSIGHTS
# =================================================================
elif "Insight" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    num_cols = get_numeric(df)
    cat_cols = get_cat_cols(df)

    st.markdown("<h2>🤖 Auto Insight Generator</h2>", unsafe_allow_html=True)

    money_col = next((c for c in num_cols if any(k in c.lower() for k in ["total","amount","sales"])), num_cols[0] if num_cols else None)

    if st.button("⚡ Generate All Insights", use_container_width=True):
        insights = []
        if money_col:
            insights.append(("💰", f"Total Revenue: **₹{df[money_col].sum():,.2f}**"))
            insights.append(("📈", f"Average Order Value: **₹{df[money_col].mean():,.2f}**"))
            insights.append(("🔺", f"Highest Transaction: **₹{df[money_col].max():,.2f}**"))
            insights.append(("🔻", f"Lowest Transaction: **₹{df[money_col].min():,.2f}**"))
            skew = df[money_col].skew()
            insights.append(("📐", f"Revenue Skewness: **{skew:.2f}** — {'Right skewed (few high values)' if skew > 0 else 'Left skewed'}"))

        for c in cat_cols[:5]:
            top = df[c].value_counts().idxmax()
            cnt = df[c].value_counts().max()
            if money_col:
                top_rev = df.groupby(c)[money_col].sum().idxmax()
                insights.append(("🏆", f"Highest Revenue {c}: **{top_rev}**"))
            insights.append(("📌", f"Most Frequent {c}: **{top}** ({cnt} records)"))

        for ic, text in insights:
            st.markdown(f"""<div class='insight-box'>
                <span class='icon'>{ic}</span>{text}
            </div>""", unsafe_allow_html=True)

        if money_col and len(num_cols) > 1:
            st.markdown("### 🔗 Auto Correlation Findings")
            corr = df[num_cols].corr()[money_col].drop(money_col).sort_values(ascending=False)
            for feat, val in corr.items():
                emoji = "🟢" if val > 0.5 else ("🟡" if val > 0.2 else "🔴")
                st.markdown(f"""<div class='insight-box'>
                    {emoji} <b>{feat}</b> → {money_col}: correlation = <b>{val:.4f}</b>
                </div>""", unsafe_allow_html=True)

# =================================================================
# PRODUCT ANALYSIS
# =================================================================
elif "Product" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    cat_cols = get_cat_cols(df)
    num_cols = get_numeric(df)

    st.markdown("<h2>🛒 Product Analysis & Recommendations</h2>", unsafe_allow_html=True)

    prod_col  = next((c for c in df.columns if "product" in c.lower() or "item" in c.lower() or "name" in c.lower()), cat_cols[0] if cat_cols else None)
    money_col = next((c for c in num_cols if any(k in c.lower() for k in ["total","amount","sales"])), num_cols[0] if num_cols else None)

    tab1, tab2, tab3 = st.tabs(["🏆 Top Products","🤖 Recommendations","🛒 Basket Concept"])

    with tab1:
        if prod_col and money_col:
            n   = st.slider("Top N products", 5, 30, 10)
            top = df.groupby(prod_col)[money_col].sum().sort_values(ascending=False).head(n)
            fig = px.bar(top.reset_index(), x=money_col, y=prod_col, orientation='h',
                         color=money_col, color_continuous_scale=["#1a1e28","#f97316"],
                         title=f"Top {n} Products by Revenue")
            apply_theme(fig)
            st.plotly_chart(fig, use_container_width=True)

            cnt  = df[prod_col].value_counts().head(n)
            fig2 = px.bar(cnt.reset_index(), x=prod_col, y="count",
                          color_discrete_sequence=["#3b82f6"],
                          title=f"Top {n} Products by Order Count")
            apply_theme(fig2)
            st.plotly_chart(fig2, use_container_width=True)

    with tab2:
        if prod_col:
            st.markdown("### 🤖 Top Recommended Products")
            rec = df[prod_col].value_counts().head(5)
            for i, (name, cnt) in enumerate(rec.items(), 1):
                st.markdown(f"""<div class='insight-box'>
                    <b>#{i}</b> 🏆 {name} — <b>{cnt:,} orders</b>
                </div>""", unsafe_allow_html=True)

    with tab3:
        st.markdown("""
        ### 🛒 Market Basket Analysis Concept
        <div class='insight-box'>
            <b>Concept:</b> Customers who buy <b>Product A</b> also tend to buy <b>Product B</b>.<br>
            This uses Association Rules (Apriori Algorithm) via the <code>mlxtend</code> library.<br>
            <br>
            Example: <em>"Customers buying headphones also buy chargers"</em>
        </div>
        """, unsafe_allow_html=True)

        try:
            from mlxtend.frequent_patterns import apriori, association_rules
            if prod_col:
                basket = pd.crosstab(df.index, df[prod_col]) > 0
                freq   = apriori(basket, min_support=0.01, use_colnames=True)
                if len(freq):
                    rules = association_rules(freq, metric="lift", min_threshold=1.0)
                    if len(rules):
                        rules["antecedents"] = rules["antecedents"].apply(lambda x: ", ".join(list(x)))
                        rules["consequents"] = rules["consequents"].apply(lambda x: ", ".join(list(x)))
                        st.dataframe(rules[["antecedents","consequents","support","confidence","lift"]].head(10), use_container_width=True)
                    else:
                        st.info("No strong association rules found with current thresholds.")
                else:
                    st.info("No frequent itemsets found.")
        except ImportError:
            st.info("Install mlxtend (`pip install mlxtend`) to enable Basket Analysis.")

# =================================================================
# DATASET COMPARISON
# =================================================================
elif "Comparison" in page:
    st.markdown("<h2>🌐 Multi-Dataset Comparison</h2>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Dataset 1")
        f1 = st.file_uploader("Upload Dataset 1", type=["csv","xlsx","xls"], key="ds1")
        if f1:
            df1 = preprocess_data(load_data(f1))
            st.session_state.df2_1 = df1
            st.success(f"✅ {len(df1):,} rows × {len(df1.columns)} cols")

    with col2:
        st.markdown("### Dataset 2")
        f2 = st.file_uploader("Upload Dataset 2", type=["csv","xlsx","xls"], key="ds2")
        if f2:
            df2 = preprocess_data(load_data(f2))
            st.session_state.df2_2 = df2
            st.success(f"✅ {len(df2):,} rows × {len(df2.columns)} cols")

    if "df2_1" in st.session_state and "df2_2" in st.session_state:
        d1 = st.session_state.df2_1
        d2 = st.session_state.df2_2
        if st.button("🔍 Compare Datasets"):
            num1   = get_numeric(d1)
            num2   = get_numeric(d2)
            common = list(set(num1) & set(num2))

            c1, c2, c3, c4 = st.columns(4)
            c1.metric("DS1 Rows", f"{len(d1):,}")
            c2.metric("DS2 Rows", f"{len(d2):,}")
            c3.metric("DS1 Cols", len(d1.columns))
            c4.metric("DS2 Cols", len(d2.columns))

            if common:
                col_c     = st.selectbox("Compare column", common)
                comp_data = pd.DataFrame({
                    "Dataset": ["Dataset 1","Dataset 2"],
                    "Sum":  [d1[col_c].sum(),  d2[col_c].sum()],
                    "Mean": [d1[col_c].mean(), d2[col_c].mean()],
                    "Max":  [d1[col_c].max(),  d2[col_c].max()],
                })
                st.dataframe(comp_data, use_container_width=True)

                fig = go.Figure(data=[
                    go.Bar(name="Dataset 1", x=["Sum","Mean","Max"],
                           y=[d1[col_c].sum(), d1[col_c].mean(), d1[col_c].max()],
                           marker_color="#f97316"),
                    go.Bar(name="Dataset 2", x=["Sum","Mean","Max"],
                           y=[d2[col_c].sum(), d2[col_c].mean(), d2[col_c].max()],
                           marker_color="#3b82f6"),
                ])
                fig.update_layout(barmode='group', title=f"Comparison: {col_c}", **PLOTLY_LAYOUT)
                st.plotly_chart(fig, use_container_width=True)

# =================================================================
# REAL-TIME SIMULATION
# =================================================================
elif "Simulation" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    num_cols = get_numeric(df)
    cat_cols = get_cat_cols(df)

    st.markdown("<h2>🔁 Real-Time Order Simulation</h2>", unsafe_allow_html=True)

    import random
    import time

    n_orders  = st.slider("Orders to simulate", 5, 50, 10)
    money_col = next((c for c in num_cols if any(k in c.lower() for k in ["total","amount","sales"])), num_cols[0] if num_cols else None)

    if st.button("▶️ Simulate Orders", use_container_width=True):
        simulated   = []
        placeholder = st.empty()
        for i in range(n_orders):
            order = {
                "Order #": f"SIM-{1000+i}",
                "Value":   random.randint(100, 10000),
                "Status":  random.choice(["Completed","Pending","Processing","Shipped"]),
            }
            if cat_cols:
                for c in cat_cols[:2]:
                    order[c] = random.choice(df[c].unique().tolist())
            simulated.append(order)
            sim_df = pd.DataFrame(simulated)
            placeholder.dataframe(sim_df, use_container_width=True)
            time.sleep(0.1)

        sim_df = pd.DataFrame(simulated)
        total  = sim_df["Value"].sum()
        col1, col2, col3 = st.columns(3)
        col1.metric("Orders Simulated",        f"{n_orders}")
        col2.metric("Total Simulated Revenue", f"₹{total:,}")
        col3.metric("Avg Order Value",         f"₹{total/n_orders:,.0f}")

        fig = px.bar(sim_df, x="Order #", y="Value", color="Status",
                     color_discrete_sequence=ORANGE_PALETTE,
                     title="Simulated Order Values")
        apply_theme(fig)
        st.plotly_chart(fig, use_container_width=True)

# =================================================================
# REPORT GENERATOR
# =================================================================
elif "Report" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    num_cols = get_numeric(df)
    cat_cols = get_cat_cols(df)

    st.markdown("<h2>🧾 Auto Report Generator</h2>", unsafe_allow_html=True)

    money_col = next((c for c in num_cols if any(k in c.lower() for k in ["total","amount","sales"])), num_cols[0] if num_cols else None)

    if st.button("📄 Generate Full Report", use_container_width=True):
        report_lines = []
        report_lines.append("# 🟠 Dravidian Data Mart — Auto Generated Report\n")
        report_lines.append(f"**Generated:** {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n---\n")

        report_lines.append("## 📊 Dataset Overview\n")
        report_lines.append(f"- **Total Records:** {len(df):,}\n")
        report_lines.append(f"- **Total Columns:** {len(df.columns)}\n")
        report_lines.append(f"- **Numeric Columns:** {len(num_cols)}\n")
        report_lines.append(f"- **Categorical Columns:** {len(cat_cols)}\n\n")

        if money_col:
            report_lines.append("## 💰 Revenue Insights\n")
            report_lines.append(f"- **Total Revenue:** ₹{df[money_col].sum():,.2f}\n")
            report_lines.append(f"- **Average Order:** ₹{df[money_col].mean():,.2f}\n")
            report_lines.append(f"- **Maximum Sale:** ₹{df[money_col].max():,.2f}\n")
            report_lines.append(f"- **Minimum Sale:** ₹{df[money_col].min():,.2f}\n")
            report_lines.append(f"- **Std Deviation:** ₹{df[money_col].std():,.2f}\n\n")

        for c in cat_cols[:5]:
            top = df[c].value_counts().idxmax()
            report_lines.append(f"- **Top {c}:** {top}\n")

        report_lines.append("\n## 📈 Statistical Summary\n\n")
        report_lines.append("```\n")
        report_lines.append(df.describe().to_string())
        report_lines.append("\n```\n\n")

        report_lines.append("## 🔗 Top Correlations\n\n")
        if len(num_cols) >= 2:
            corr = df[num_cols].corr().unstack().sort_values(ascending=False)
            corr = corr[corr < 1].drop_duplicates().head(5)
            for (c1, c2), v in corr.items():
                report_lines.append(f"- **{c1} ↔ {c2}:** {v:.4f}\n")

        report_content = "".join(report_lines)
        st.markdown(report_content)
        st.download_button("⬇️ Download Report (.md)",
                           report_content.encode(), "report.md", "text/markdown")

        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.lib import colors
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
            from reportlab.lib.styles import getSampleStyleSheet
            import io
            buf  = io.BytesIO()
            doc  = SimpleDocTemplate(buf, pagesize=A4)
            styles = getSampleStyleSheet()
            story  = [Paragraph("Dravidian Data Mart — Report", styles['Title']), Spacer(1, 20)]
            for line in report_lines[:30]:
                clean = line.replace("**","").replace("#","").replace("`","").strip()
                if clean:
                    story.append(Paragraph(clean, styles['Normal']))
                    story.append(Spacer(1, 6))
            doc.build(story)
            st.download_button("⬇️ Download PDF Report",
                               buf.getvalue(), "report.pdf", "application/pdf")
        except ImportError:
            st.info("Install reportlab (`pip install reportlab`) for PDF export.")

# =================================================================
# QUERY SYSTEM
# =================================================================
elif "Query" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    cat_cols = get_cat_cols(df)
    num_cols = get_numeric(df)

    st.markdown("<h2>❓ Dynamic Query System</h2>", unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["🔍 Natural Filter", "🐼 Pandas Query"])

    with tab1:
        st.markdown("### Filter by any column value")
        col_sel = st.selectbox("Select column", df.columns.tolist())
        if df[col_sel].dtype == object:
            val    = st.selectbox("Value", ["All"] + sorted(df[col_sel].astype(str).unique().tolist()))
            result = df if val == "All" else df[df[col_sel].astype(str) == val]
        else:
            mn, mx = float(df[col_sel].min()), float(df[col_sel].max())
            rng    = st.slider("Range", mn, mx, (mn, mx))
            result = df[(df[col_sel] >= rng[0]) & (df[col_sel] <= rng[1])]

        st.markdown(f"**{len(result):,} records found**")
        st.dataframe(result, use_container_width=True)
        if num_cols:
            mc = num_cols[0]
            col1, col2 = st.columns(2)
            col1.metric("Sum", f"{result[mc].sum():,.2f}")
            col2.metric("Avg", f"{result[mc].mean():,.2f}")

    with tab2:
        st.markdown("### Write a pandas query expression")
        st.code('Example: `Total_amount > 1000` or `City == "Chennai"`')
        query_str = st.text_input("Query Expression:")
        if query_str:
            try:
                qresult = df.query(query_str)
                st.success(f"✅ {len(qresult):,} records matched")
                st.dataframe(qresult, use_container_width=True)
            except Exception as e:
                st.error(f"Query error: {e}")

# =================================================================
# 3D VISUALIZATION
# =================================================================
elif "3D" in page:
    if not require_data():
        st.stop()
    df = st.session_state.df
    num_cols = get_numeric(df)
    cat_cols = get_cat_cols(df)

    st.markdown("<h2>📊 3D Visualization</h2>", unsafe_allow_html=True)

    if len(num_cols) >= 3:
        x_c     = st.selectbox("X Axis", num_cols, index=0, key="3dx")
        y_c     = st.selectbox("Y Axis", num_cols, index=1, key="3dy")
        z_c     = st.selectbox("Z Axis", num_cols, index=2, key="3dz")
        color_c = st.selectbox("Color by", ["None"] + cat_cols, key="3dc")
        size_c  = st.selectbox("Size by",  ["None"] + num_cols,  key="3ds")

        color_c = None if color_c == "None" else color_c
        size_c  = None if size_c  == "None" else size_c

        if st.button("🌐 Render 3D Chart"):
            fig = px.scatter_3d(df.dropna(subset=[x_c, y_c, z_c]),
                                x=x_c, y=y_c, z=z_c,
                                color=color_c, size=size_c,
                                color_discrete_sequence=ORANGE_PALETTE,
                                color_continuous_scale=["#3b82f6","#f97316"],
                                opacity=0.75,
                                title=f"3D Plot: {x_c} × {y_c} × {z_c}")
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#e8eaf0"),
                scene=dict(
                    bgcolor="rgba(13,15,20,0.9)",
                    xaxis=dict(gridcolor="#252a38"),
                    yaxis=dict(gridcolor="#252a38"),
                    zaxis=dict(gridcolor="#252a38"),
                )
            )
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Need at least 3 numeric columns for 3D visualization.")

# =================================================================
# FALLBACK
# =================================================================
else:
    st.markdown(f"<h2>{page}</h2>", unsafe_allow_html=True)
    st.info("Select a page from the sidebar to get started!")