  %%writefile app.py
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Dashboard Innovators",
    page_icon="📊",
    layout="wide"
)

# ---------- PROFESSIONAL THEME ----------
st.markdown("""
<style>
.stApp {
    background-color: #F4F7FC;
}
[data-testid="stSidebar"] {
    background-color: #101B3D;
}
[data-testid="stSidebar"] * {
    color: white !important;
}
.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #14244A;
}
.subtitle {
    color: #64748B;
    font-size: 15px;
}
.kpi-card {
    background: white;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #E2E8F0;
    box-shadow: 0px 4px 15px rgba(20,36,74,0.06);
}
.kpi-label {
    font-size: 14px;
    color: #64748B;
}
.kpi-value {
    font-size: 28px;
    font-weight: 800;
    color: #14244A;
}
.section-title {
    font-size: 23px;
    font-weight: 700;
    color: #14244A;
}
</style>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
st.sidebar.markdown("# 📊 Dashboard")
st.sidebar.markdown("### Dashboard Innovators")
st.sidebar.caption("Data Science Analytics")

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    ["Overview", "Analytics", "Data Insights", "Reports"]
)

uploaded_file = st.sidebar.file_uploader(
    "Upload Dataset",
    type=["csv", "xlsx"]
)

st.sidebar.divider()
st.sidebar.caption("Academic Project | AY 2026–2027")

# ---------- HEADER ----------
st.markdown(
    '<div class="main-title">Executive Analytics Overview</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Real-time dataset analytics, performance metrics, and category insights.</div>',
    unsafe_allow_html=True
)

st.write("")

if uploaded_file is None:
    st.info("Upload a CSV or Excel dataset using the sidebar to begin.")

    c1, c2, c3 = st.columns(3)

    c1.markdown("""
    <div class="kpi-card">
    <div class="kpi-label">Dashboard Features</div>
    <div class="kpi-value">Interactive</div>
    <p>Dynamic analytics and visualizations</p>
    </div>
    """, unsafe_allow_html=True)

    c2.markdown("""
    <div class="kpi-card">
    <div class="kpi-label">Data Processing</div>
    <div class="kpi-value">Automated</div>
    <p>CSV and Excel dataset support</p>
    </div>
    """, unsafe_allow_html=True)

    c3.markdown("""
    <div class="kpi-card">
    <div class="kpi-label">Reports</div>
    <div class="kpi-value">Downloadable</div>
    <p>Export analyzed data as CSV</p>
    </div>
    """, unsafe_allow_html=True)

    st.stop()

# ---------- READ DATA ----------
try:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)
except Exception as e:
    st.error(f"Could not read the dataset: {e}")
    st.stop()

# ---------- FILTERS ----------
st.sidebar.markdown("### Dataset Filters")

categorical_columns = df.select_dtypes(
    include=["object", "category"]
).columns.tolist()

filtered_df = df.copy()

if categorical_columns:
    filter_column = st.sidebar.selectbox(
        "Filter by Category",
        ["All"] + categorical_columns
    )

    if filter_column != "All":
        values = df[filter_column].dropna().unique().tolist()

        selected_values = st.sidebar.multiselect(
            "Select Values",
            values,
            default=values
        )

        filtered_df = filtered_df[
            filtered_df[filter_column].isin(selected_values)
        ]

numeric_columns = filtered_df.select_dtypes(
    include="number"
).columns.tolist()

# ---------- KPI CARDS ----------
total_records = len(filtered_df)
total_columns = len(filtered_df.columns)
missing_values = filtered_df.isnull().sum().sum()

average_value = (
    filtered_df[numeric_columns[0]].mean()
    if numeric_columns else 0
)

k1, k2, k3, k4 = st.columns(4)

k1.metric("📁 Total Records", f"{total_records:,}")
k2.metric("📋 Total Columns", f"{total_columns:,}")
k3.metric("⚠️ Missing Values", f"{missing_values:,}")
k4.metric("📈 Average Value", f"{average_value:,.2f}")

st.divider()

# ---------- OVERVIEW ----------
if page == "Overview":

    st.markdown(
        '<div class="section-title">📊 Analytics Overview</div>',
        unsafe_allow_html=True
    )

    chart1, chart2 = st.columns(2)

    with chart1:
        if categorical_columns:
            category = categorical_columns[0]

            category_data = (
                filtered_df[category]
                .value_counts()
                .reset_index()
            )

            category_data.columns = [category, "Count"]

            fig = px.pie(
                category_data,
                names=category,
                values="Count",
                hole=0.55,
                title="Category Share Distribution",
                color_discrete_sequence=px.colors.qualitative.Bold
            )

            fig.update_layout(
                template="plotly_white",
                height=400
            )

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No categorical columns available.")

    with chart2:
        if numeric_columns:
            num = numeric_columns[0]

            fig = px.histogram(
                filtered_df,
                x=num,
                title=f"{num} Distribution",
                color_discrete_sequence=["#6366F1"]
            )

            fig.update_layout(
                template="plotly_white",
                height=400
            )

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No numerical columns available.")

    if len(numeric_columns) >= 2:
        fig = px.scatter(
            filtered_df,
            x=numeric_columns[0],
            y=numeric_columns[1],
            title="Numeric Relationship Analysis",
            color_discrete_sequence=["#4F46E5"]
        )

        fig.update_layout(template="plotly_white")

        st.plotly_chart(fig, use_container_width=True)

# ---------- ANALYTICS ----------
elif page == "Analytics":

    st.header("📈 Advanced Analytics")

    if numeric_columns:
        selected_num = st.selectbox(
            "Select Numerical Column",
            numeric_columns
        )

        fig = px.box(
            filtered_df,
            y=selected_num,
            title=f"{selected_num} - Statistical Distribution",
            color_discrete_sequence=["#6366F1"]
        )

        fig.update_layout(template="plotly_white")

        st.plotly_chart(fig, use_container_width=True)

        fig2 = px.histogram(
            filtered_df,
            x=selected_num,
            nbins=30,
            title=f"{selected_num} Frequency Analysis",
            color_discrete_sequence=["#0EA5E9"]
        )

        fig2.update_layout(template="plotly_white")

        st.plotly_chart(fig2, use_container_width=True)

    else:
        st.warning("No numerical data found.")

# ---------- DATA INSIGHTS ----------
elif page == "Data Insights":

    st.header("🧠 Data Insights")

    st.subheader("Statistical Summary")

    if numeric_columns:
        st.dataframe(
            filtered_df[numeric_columns].describe(),
            use_container_width=True
        )

    st.subheader("Data Quality Report")

    quality = pd.DataFrame({
        "Column": filtered_df.columns,
        "Missing Values": filtered_df.isnull().sum().values,
        "Data Type": filtered_df.dtypes.astype(str).values,
        "Unique Values": filtered_df.nunique().values
    })

    st.dataframe(
        quality,
        use_container_width=True
    )

    st.subheader("Key Findings")

    st.write(f"• Total records analyzed: {len(filtered_df):,}")
    st.write(f"• Total columns: {len(filtered_df.columns)}")
    st.write(f"• Total missing values: {filtered_df.isnull().sum().sum():,}")

    if numeric_columns:
        top_column = numeric_columns[0]

        st.write(
            f"• Highest {top_column}: "
            f"{filtered_df[top_column].max():,.2f}"
        )

        st.write(
            f"• Lowest {top_column}: "
            f"{filtered_df[top_column].min():,.2f}"
        )

# ---------- REPORTS ----------
elif page == "Reports":

    st.header("📄 Dataset Reports")

    st.subheader("Dataset Preview")

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

    st.subheader("Export Report")

    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download CSV Report",
        data=csv_data,
        file_name="Dashboard_Innovators_Report.csv",
        mime="text/csv"
    )

st.divider()

st.caption(
    "Dashboard Innovators | Data Science Dashboard Development | AY 2026–2027"
)
