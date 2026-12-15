  import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Dashboard Innovators",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ================= PROFESSIONAL DESIGN =================
st.markdown("""
<style>
.stApp {
    background-color: #F1F5F9;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0F172A, #1E3A8A);
}
[data-testid="stSidebar"] * {
    color: white !important;
}
.block-container {
    padding-top: 2rem;
}
h1, h2, h3 {
    color: #0F172A;
    font-weight: 800;
}
div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.04);
}
div[data-testid="stMetricValue"] {
    color: #1D4ED8;
    font-weight: 800;
}
</style>
""", unsafe_allow_html=True)

# ================= SIDEBAR =================
st.sidebar.markdown("# 📊 DASHBOARD")
st.sidebar.markdown("### INNOVATORS")
st.sidebar.caption("DATA SCIENCE ANALYTICS")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    ["Executive Overview", "Analytics", "Data Insights", "Reports"]
)

uploaded_file = st.sidebar.file_uploader(
    "Upload Dataset",
    type=["csv", "xlsx"]
)

st.sidebar.divider()
st.sidebar.caption("Academic Project | 2026–2027")

# ================= DEMO DATA =================
np.random.seed(42)

demo_df = pd.DataFrame({
    "Category": np.random.choice(
        ["Predictive Modeling", "NLP", "Computer Vision",
         "Time-Series", "Anomaly Detection"], 300
    ),
    "Records": np.random.randint(1000, 7000, 300),
    "Accuracy": np.random.uniform(90, 99, 300).round(2),
    "Performance": np.random.uniform(75, 100, 300).round(2),
    "Status": np.random.choice(["Verified", "Processing"], 300),
    "Month": np.random.choice(
        ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
         "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 300
    )
})

# ================= LOAD DATA =================
if uploaded_file:
    try:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
    except Exception as e:
        st.error(f"Unable to read dataset: {e}")
        st.stop()
else:
    df = demo_df.copy()

numeric_cols = df.select_dtypes(include="number").columns.tolist()
categorical_cols = df.select_dtypes(
    include=["object", "category"]
).columns.tolist()

# ================= HEADER =================
st.markdown("# 📊 Executive Analytics Overview")
st.markdown(
    "Real-time dataset analytics, category performance, "
    "data quality, and intelligent insights."
)

if not uploaded_file:
    st.info("Demo mode: Upload your CSV or Excel dataset using the sidebar.")

# ================= KPI CARDS =================
total_records = len(df)
total_columns = len(df.columns)
missing_values = int(df.isnull().sum().sum())
average_value = df[numeric_cols[0]].mean() if numeric_cols else 0

c1, c2, c3, c4 = st.columns(4)

c1.metric("📁 Total Records", f"{total_records:,}")
c2.metric("📋 Total Columns", f"{total_columns:,}")
c3.metric("⚠️ Missing Values", f"{missing_values:,}")
c4.metric("📈 Average Value", f"{average_value:,.2f}")

st.divider()

# ================= EXECUTIVE OVERVIEW =================
if page == "Executive Overview":

    st.subheader("📈 Performance Overview")

    left, right = st.columns(2)

    with left:
        if numeric_cols:
            selected_metric = st.selectbox(
                "Select numerical metric",
                numeric_cols
            )

            fig = px.line(
                df.reset_index(),
                x="index",
                y=selected_metric,
                title="Performance Trend",
                markers=True
            )

            fig.update_layout(
                template="plotly_white",
                height=400
            )

            st.plotly_chart(fig, use_container_width=True)

    with right:
        if categorical_cols:
            selected_category = st.selectbox(
                "Select category",
                categorical_cols
            )

            category_data = (
                df[selected_category]
                .value_counts()
                .reset_index()
            )

            category_data.columns = [
                selected_category, "Count"
            ]

            fig = px.pie(
                category_data,
                names=selected_category,
                values="Count",
                hole=0.55,
                title="Category Share Distribution"
            )

            fig.update_layout(
                template="plotly_white",
                height=400
            )

            st.plotly_chart(fig, use_container_width=True)

    st.subheader("📊 Category Throughput Comparison")

    if categorical_cols:
        category_data = (
            df[categorical_cols[0]]
            .value_counts()
            .reset_index()
        )

        category_data.columns = [
            categorical_cols[0], "Count"
        ]

        fig = px.bar(
            category_data,
            x=categorical_cols[0],
            y="Count",
            color="Count",
            text_auto=True,
            title="Category Performance"
        )

        fig.update_layout(
            template="plotly_white",
            height=400
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("📋 Dataset Records")
    st.dataframe(df.head(15), use_container_width=True)

# ================= ANALYTICS =================
elif page == "Analytics":

    st.subheader("📈 Advanced Analytics")

    if len(numeric_cols) >= 2:

        x_col = st.selectbox("X Axis", numeric_cols)
        y_col = st.selectbox("Y Axis", numeric_cols, index=1)

        fig = px.scatter(
            df,
            x=x_col,
            y=y_col,
            color=categorical_cols[0] if categorical_cols else None,
            title="Relationship Analysis",
            template="plotly_white"
        )

        st.plotly_chart(fig, use_container_width=True)

        correlation = df[numeric_cols].corr()

        fig = px.imshow(
            correlation,
            text_auto=".2f",
            color_continuous_scale="Blues",
            title="Correlation Matrix"
        )

        st.plotly_chart(fig, use_container_width=True)

    if numeric_cols:
        selected_metric = st.selectbox(
            "Distribution Metric",
            numeric_cols,
            key="distribution"
        )

        fig = px.histogram(
            df,
            x=selected_metric,
            nbins=30,
            title="Statistical Distribution",
            template="plotly_white"
        )

        st.plotly_chart(fig, use_container_width=True)

# ================= DATA INSIGHTS =================
elif page == "Data Insights":

    st.subheader("🧠 Data Quality & Insights")

    quality_df = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Missing Values": df.isnull().sum().values,
        "Unique Values": df.nunique().values
    })

    st.dataframe(quality_df, use_container_width=True)

    st.subheader("Automated Statistical Insights")

    st.success(
        f"Dataset contains {total_records:,} records "
        f"and {total_columns} columns."
    )

    st.info(
        f"Missing values detected: {missing_values:,}"
    )

    if numeric_cols:
        for column in numeric_cols[:5]:
            st.write(
                f"**{column}** — Mean: "
                f"{df[column].mean():,.2f} | "
                f"Maximum: {df[column].max():,.2f} | "
                f"Minimum: {df[column].min():,.2f}"
            )

# ================= REPORTS =================
elif page == "Reports":

    st.subheader("📄 Reports & Export")

    if numeric_cols:
        st.dataframe(
            df[numeric_cols].describe(),
            use_container_width=True
        )

    csv_file = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Dataset Report",
        data=csv_file,
        file_name="Dashboard_Innovators_Report.csv",
        mime="text/csv"
    )

    st.success("Report is ready for download.")

# ================= FOOTER =================
st.divider()

st.markdown("""
<div style="text-align:center;color:#64748B;padding:15px">
<b>Dashboard Innovators</b><br>
Data Science Dashboard Development<br>
Academic Year 2026–2027
</div>
""", unsafe_allow_html=True)
