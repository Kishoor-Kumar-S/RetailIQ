import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from sqlalchemy import create_engine
import os

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="RetailIQ Dashboard",
    page_icon="🛒",
    layout="wide",
)

# ── DB Connection ─────────────────────────────────────────────────────────────
@st.cache_resource
def get_engine():
    db_url = os.getenv("DATABASE_URL", "postgresql://airflow:airflow@localhost:5432/airflow")
    return create_engine(db_url)

@st.cache_data(ttl=300)
def load_data(query):
    engine = get_engine()
    return pd.read_sql(query, engine)

# ── Header ────────────────────────────────────────────────────────────────────
st.title("🛒 RetailIQ — Business Intelligence Dashboard")
st.markdown("Real-time retail analytics powered by PySpark · Delta Lake · Airflow")
st.divider()

# ── KPI Cards ────────────────────────────────────────────────────────────────
kpi_query = """
    SELECT
        SUM(revenue)              AS total_revenue,
        COUNT(DISTINCT sale_id)   AS total_orders,
        ROUND(AVG(revenue), 2)    AS avg_order_value,
        COUNT(DISTINCT customer_id) AS total_customers
    FROM fact_sales
"""
kpi = load_data(kpi_query).iloc[0]

col1, col2, col3, col4 = st.columns(4)
col1.metric("💰 Total Revenue",     f"₹{kpi['total_revenue']:,.0f}")
col2.metric("📦 Total Orders",      f"{kpi['total_orders']:,}")
col3.metric("🧾 Avg Order Value",   f"₹{kpi['avg_order_value']:,.2f}")
col4.metric("👥 Total Customers",   f"{kpi['total_customers']:,}")

st.divider()

# ── Revenue Trend ─────────────────────────────────────────────────────────────
st.subheader("📈 Monthly Revenue Trend")
revenue_query = """
    SELECT
        DATE_TRUNC('month', sale_date) AS month,
        SUM(revenue)                   AS monthly_revenue
    FROM fact_sales
    GROUP BY 1 ORDER BY 1
"""
rev_df = load_data(revenue_query)
fig1 = px.line(rev_df, x="month", y="monthly_revenue",
               title="Monthly Revenue", markers=True,
               color_discrete_sequence=["#4F8EF7"])
st.plotly_chart(fig1, use_container_width=True)

# ── Top Products & Customer Segmentation ─────────────────────────────────────
col_a, col_b = st.columns(2)

with col_a:
    st.subheader("🏆 Top 10 Products by Revenue")
    prod_query = """
        SELECT p.product_name, SUM(f.revenue) AS revenue
        FROM fact_sales f
        JOIN dim_product p ON f.product_id = p.product_id
        GROUP BY 1 ORDER BY 2 DESC LIMIT 10
    """
    prod_df = load_data(prod_query)
    fig2 = px.bar(prod_df, x="revenue", y="product_name",
                  orientation="h", color="revenue",
                  color_continuous_scale="Blues")
    st.plotly_chart(fig2, use_container_width=True)

with col_b:
    st.subheader("👥 Customer Segmentation")
    seg_query = """
        SELECT c.segment, SUM(f.revenue) AS revenue
        FROM fact_sales f
        JOIN dim_customer c ON f.customer_id = c.customer_id
        GROUP BY 1 ORDER BY 2 DESC
    """
    seg_df = load_data(seg_query)
    fig3 = px.pie(seg_df, names="segment", values="revenue",
                  color_discrete_sequence=px.colors.qualitative.Set2)
    st.plotly_chart(fig3, use_container_width=True)

# ── Regional Sales ────────────────────────────────────────────────────────────
st.subheader("🌍 Regional Sales Insights")
region_query = """
    SELECT c.city, SUM(f.revenue) AS revenue, COUNT(f.sale_id) AS orders
    FROM fact_sales f
    JOIN dim_customer c ON f.customer_id = c.customer_id
    GROUP BY 1 ORDER BY 2 DESC LIMIT 15
"""
region_df = load_data(region_query)
fig4 = px.bar(region_df, x="city", y="revenue",
              color="orders", title="Revenue by City",
              color_continuous_scale="Teal")
st.plotly_chart(fig4, use_container_width=True)

st.caption("RetailIQ · Built by Kishoor · Data refreshes every 5 minutes")
