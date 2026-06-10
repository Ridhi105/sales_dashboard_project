import streamlit as st

from data_loader import load_data
from kpi_cal import calculate_kpis

from charts import (
    sales_trend,
    profit_trend,
    top_products,
    sales_by_region,
    category_sales
)

st.set_page_config(
    page_title="Sales & Revenue Dashboard",
    layout="wide"
)

st.title("📊 Sales & Revenue Analysis Dashboard")

uploaded_file = st.file_uploader(
    "Upload Sales Dataset",
    type=["csv"]
)

if uploaded_file:

    df = load_data(uploaded_file)

    st.sidebar.header("Filters")

    region = st.sidebar.multiselect(
        "Region",
        options=df["Region"].unique(),
        default=df["Region"].unique()
    )

    category = st.sidebar.multiselect(
        "Category",
        options=df["Category"].unique(),
        default=df["Category"].unique()
    )

    filtered_df = df[
        (df["Region"].isin(region)) &
        (df["Category"].isin(category))
    ]

    kpis = calculate_kpis(filtered_df)

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Total Sales",
        f"${kpis['Sales']:,.0f}"
    )

    c2.metric(
        "Total Profit",
        f"${kpis['Profit']:,.0f}"
    )

    c3.metric(
        "Orders",
        kpis['Orders']
    )

    c4, c5, c6 = st.columns(3)

    c4.metric(
        "Quantity Sold",
        kpis['Quantity']
    )

    c5.metric(
        "Top Product",
        kpis['Top Product']
    )

    c6.metric(
        "Top Region",
        kpis['Top Region']
    )

    st.plotly_chart(
        sales_trend(filtered_df),
        use_container_width=True
    )

    st.plotly_chart(
        profit_trend(filtered_df),
        use_container_width=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            top_products(filtered_df),
            use_container_width=True
        )

    with col2:
        st.plotly_chart(
            sales_by_region(filtered_df),
            use_container_width=True
        )

    st.plotly_chart(
        category_sales(filtered_df),
        use_container_width=True
    )

else:
    st.info("Please upload your ecommerce_sales_data.csv file.")