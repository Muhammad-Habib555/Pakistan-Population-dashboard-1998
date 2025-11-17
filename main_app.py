import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------------------------------
# Page Config
# ---------------------------------------------------------
st.set_page_config(
    page_title="Pakistan Population Dashboard",
    layout="wide",
    page_icon="📊"
)

# ---------------------------------------------------------
# THEME: Global Modern Styling (Safe CSS)
# ---------------------------------------------------------
st.markdown("""
<style>

/* ---------- GLOBAL FONT & PAGE STYLE ---------- */
html, body, textarea, input {
    font-family: 'Segoe UI', sans-serif !important;
}

/* Reduces side blank spacing */
.block-container {
    padding-top: 1rem;
}

/* Heading colors */
h1, h2, h3, h4 {
    color: #4B0082 !important;
}


/* ---------- SIDEBAR DESIGN ---------- */
[data-testid="stSidebar"] {
    background-color: #f5f6fa !important;
    padding: 15px;
    border-right: 1px solid #ddd;
}

.sidebar-title {
    font-size: 22px;
    font-weight: bold;
    color: #4B0082;
}


/* ---------- KPI CARD (Glassmorphism) ---------- */
.kpi-card {
    background: rgba(255, 255, 255, 0.65);
    backdrop-filter: blur(12px);
    border-radius: 16px;
    padding: 18px;
    text-align: center;
    box-shadow: 0px 6px 18px rgba(0,0,0,0.12);
    transition: 0.25s ease-in-out;
}

.kpi-card:hover {
    transform: scale(1.03);
    box-shadow: 0px 10px 25px rgba(0,0,0,0.20);
}

.kpi-number {
    font-size: 30px;
    font-weight: bold;
    color: #4B0082;
    margin-bottom: -8px;
}

.kpi-label {
    font-size: 16px;
    opacity: 0.85;
}


/* ---------- TABS STYLING ---------- */
.stTabs [role="tab"] {
    padding: 12px 18px;
    font-size: 15px;
    font-weight: 500;
    border-radius: 10px;
}

.stTabs [role="tab"][aria-selected="true"] {
    background-color: #4B0082;
    color: white !important;
}

/* ---------- DARK MODE SUPPORT ---------- */
.dark-mode {
    background-color: #121212 !important;
    color: #f0f0f0 !important;
}
.dark-kpi {
    background: rgba(30, 30, 30, 0.75) !important;
    box-shadow: 0px 5px 20px rgba(255,255,255,0.08) !important;
}
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# DARK MODE TOGGLE
# ---------------------------------------------------------
dark_mode = st.sidebar.checkbox("🌙 Enable Dark Mode")

if dark_mode:
    st.markdown("""
        <style>
            body, .block-container { background-color: #121212 !important; color: #e6e6e6 !important; }
            [data-testid="stSidebar"] { background-color: #1f1f1f !important; }
            h1, h2, h3, h4 { color: #bb86fc !important; }
            .kpi-card { background: rgba(30,30,30,0.55) !important; }
            .kpi-number { color: #bb86fc !important; }
        </style>
    """, unsafe_allow_html=True)


# ---------------------------------------------------------
# Sidebar Header
# ---------------------------------------------------------
st.sidebar.markdown("<div class='sidebar-title'>🔎 Filters</div>", unsafe_allow_html=True)
st.sidebar.write("Filter the dataset by province, division, and district.")


# ---------------------------------------------------------
# Load Data
# ---------------------------------------------------------
@st.cache_data
def load_data():
    path = "D:/code/viual stodio codes/pakistan_data.csv"
    try:
        df = pd.read_csv(path, encoding="utf-8")
        df.columns = df.columns.str.lower().str.strip()
        return df
    except Exception as e:
        st.error(f"⚠️ Error loading CSV: {e}")
        return pd.DataFrame()

df = load_data()

if df.empty:
    st.error("⚠️ CSV could not be loaded.")
    st.stop()


# ---------------------------------------------------------
# Sidebar Filters
# ---------------------------------------------------------
required_cols = ["province", "division", "district"]
missing = [c for c in required_cols if c not in df.columns]
if missing:
    st.error(f"Missing required columns: {missing}")
    st.stop()

filtered_df = df.copy()

# Province
provinces = sorted(df["province"].dropna().unique().tolist())
selected_province = st.sidebar.selectbox("Select Province", ["All"] + provinces)
if selected_province != "All":
    filtered_df = filtered_df[filtered_df["province"] == selected_province]

# Division
divisions = sorted(filtered_df["division"].dropna().unique().tolist())
selected_division = st.sidebar.selectbox("Select Division", ["All"] + divisions)
if selected_division != "All":
    filtered_df = filtered_df[filtered_df["division"] == selected_division]

# District
districts = sorted(filtered_df["district"].dropna().unique().tolist())
selected_district = st.sidebar.selectbox("Select District", ["All"] + districts)
if selected_district != "All":
    filtered_df = filtered_df[filtered_df["district"] == selected_district]

if filtered_df.empty:
    st.warning("⚠️ No data matches your filters.")
    st.stop()


# ---------------------------------------------------------
# Column Names
# ---------------------------------------------------------
col_area = "area (sq.km)"
col_rural_all = "all sexes (rural)"
col_urban_all = "all sexes (urban)"
col_rural_male = "male (rural)"
col_rural_female = "female (rural)"
col_urban_male = "male (urban)"
col_urban_female = "female (urban)"
col_pop_1998_rural = "population 1998 (rural)"
col_pop_1998_urban = "population 1998 (urban)"


# ---------------------------------------------------------
# KPIs
# ---------------------------------------------------------
total_rural = filtered_df[col_rural_all].sum()
total_urban = filtered_df[col_urban_all].sum()
total_pop = total_rural + total_urban
total_area = filtered_df[col_area].sum()

st.markdown("## 📊 Pakistan Population Dashboard")

# KPI Row
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(f"<div class='kpi-card'><div class='kpi-number'>{total_pop:,}</div><div class='kpi-label'>Total Population</div></div>", unsafe_allow_html=True)

with c2:
    st.markdown(f"<div class='kpi-card'><div class='kpi-number'>{total_rural:,}</div><div class='kpi-label'>Rural Population</div></div>", unsafe_allow_html=True)

with c3:
    st.markdown(f"<div class='kpi-card'><div class='kpi-number'>{total_urban:,}</div><div class='kpi-label'>Urban Population</div></div>", unsafe_allow_html=True)

with c4:
    st.markdown(f"<div class='kpi-card'><div class='kpi-number'>{total_area:,}</div><div class='kpi-label'>Total Area (sq.km)</div></div>", unsafe_allow_html=True)


# ---------------------------------------------------------
# Tabs
# ---------------------------------------------------------
tab1, tab2, tab3 = st.tabs(["Overview", "Province Analysis", "Demographics"])


# -----------------------------------
# TAB 1 — Overview Charts
# -----------------------------------
with tab1:
    st.subheader("🥧 Rural vs Urban Population")

    pop_pie_df = pd.DataFrame({
        "Category": ["Rural", "Urban"],
        "Population": [total_rural, total_urban]
    })

    fig_pie = px.pie(
        pop_pie_df, names="Category", values="Population",
        color="Category",
        color_discrete_map={"Rural": "#636EFA", "Urban": "#EF553B"},
        hole=0.4
    )
    st.plotly_chart(fig_pie, use_container_width=True)

    st.subheader("🌞 Population Hierarchy Tree")
    sunburst_df = filtered_df.copy()
    sunburst_df["Total Population"] = sunburst_df[col_rural_all] + sunburst_df[col_urban_all]

    fig_sunburst = px.sunburst(
        sunburst_df,
        path=["province", "division", "district"],
        values="Total Population",
        color="Total Population",
        color_continuous_scale="viridis"
    )
    st.plotly_chart(fig_sunburst, use_container_width=True)


# -----------------------------------
# TAB 2 — Province Analysis
# -----------------------------------
with tab2:

    st.subheader("📊 Population per Province")

    province_pop_df = filtered_df.groupby("province")[
        [col_rural_all, col_urban_all]
    ].sum().reset_index()

    province_pop_df["Total Population"] = (
        province_pop_df[col_rural_all] + province_pop_df[col_urban_all]
    )

    fig_province = px.bar(
        province_pop_df,
        x="province",
        y="Total Population",
        color="province",
        text_auto=True
    )
    st.plotly_chart(fig_province, use_container_width=True)

    if col_pop_1998_rural in filtered_df.columns:
        st.subheader("📈 Historic Population (1998)")
        filtered_df["population_1998_total"] = (
            filtered_df[col_pop_1998_rural] + filtered_df[col_pop_1998_urban]
        )
        pop1998_df = filtered_df.groupby("province")["population_1998_total"].sum().reset_index()

        fig1998 = px.bar(
            pop1998_df,
            x="province",
            y="population_1998_total",
            color="province",
            text_auto=True
        )
        st.plotly_chart(fig1998, use_container_width=True)


# -----------------------------------
# TAB 3 — Demographics
# -----------------------------------
with tab3:
    st.subheader("🧍 Gender Population")

    gender_df = pd.DataFrame({
        "Gender": ["Male (Rural)", "Female (Rural)", "Male (Urban)", "Female (Urban)"],
        "Population": [
            filtered_df[col_rural_male].sum(),
            filtered_df[col_rural_female].sum(),
            filtered_df[col_urban_male].sum(),
            filtered_df[col_urban_female].sum()
        ]
    })

    fig_gender = px.bar(
        gender_df,
        x="Gender",
        y="Population",
        color="Gender",
        text_auto=True
    )
    st.plotly_chart(fig_gender, use_container_width=True)

    st.subheader("📋 Filtered Data")
    st.dataframe(filtered_df, use_container_width=True)


# ---------------------------------------------------------
# Footer
# ---------------------------------------------------------
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align:center; padding: 10px;">
    👨‍💻 Built with ❤️ using <b>Streamlit</b> + <b>Plotly</b><br>
    📅 Data Source: Pakistan Census (1998)
</div>
""", unsafe_allow_html=True)
