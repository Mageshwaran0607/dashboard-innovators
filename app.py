import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Dashboard Innovators",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Dashboard Innovators")
st.subheader("Data Science Dashboard Development")
st.caption("Interactive Data Analytics Dashboard")

# Upload dataset
uploaded_file = st.sidebar.file_uploader(
    "Upload your dataset",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    # Read dataset
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.sidebar.success("Dataset uploaded successfully!")

    st.sidebar.write("Rows:", df.shape[0])
    st.sidebar.write("Columns:", df.shape[1])

    # KPI metrics
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Records", f"{len(df):,}")
    col2.metric("Total Columns", len(df.columns))
    col3.metric(
        "Missing Values",
        f"{df.isnull().sum().sum():,}"
    )

    if numeric_columns:
        col4.metric(
            "Average Value",
            f"{df[numeric_columns[0]].mean():,.2f}"
        )
    else:
        col4.metric("Average Value", "N/A")

    st.divider()

    # Dataset preview
    st.header("Dataset Overview")

    st.dataframe(
        df,
        use_container_width=True
    )

    # Charts
    st.header("Analytics and Visualizations")

    chart_col1, chart_col2 = st.columns(2)

    categorical_columns = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    if categorical_columns:
        with chart_col1:
            category = st.selectbox(
                "Select category for distribution",
                categorical_columns
            )

            category_data = df[category].value_counts().reset_index()
            category_data.columns = [category, "Count"]

            fig = px.pie(
                category_data,
                names=category,
                values="Count",
                title=f"{category} Distribution",
                hole=0.4
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    if numeric_columns:
        with chart_col2:
            numeric_col = st.selectbox(
                "Select numeric column",
                numeric_columns
            )

            fig = px.histogram(
                df,
                x=numeric_col,
                title=f"{numeric_col} Distribution",
                color_discrete_sequence=["#6366F1"]
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    # Data insights
    st.header("Data Insights")

    if numeric_columns:
        st.write("### Statistical Summary")
        st.dataframe(
            df[numeric_columns].describe(),
            use_container_width=True
        )

    # Download cleaned data
    st.header("Download Dataset")

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Dataset as CSV",
        data=csv_data,
        file_name="dashboard_dataset.csv",
        mime="text/csv"
    )

else:
    st.info(
        "Please upload a CSV or Excel dataset "
        "using the sidebar to view your dashboard."
    )

    st.write("### Dashboard Features")
    st.markdown("""
    - Interactive KPI cards
    - Dataset preview
    - Category distribution chart
    - Numeric data visualization
    - Statistical summary
    - Dataset download
    """)
