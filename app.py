import duckdb
import streamlit as st

st.title("Website Sessions Analytics")

summary = duckdb.sql("""
    SELECT
        COUNT(*) AS total_sessions,
        AVG(session_duration_minutes) AS avg_duration_minutes,
        AVG(session_pages_visited) AS avg_pages_visited,
        AVG(session_quality_score) AS avg_quality_score
    FROM 'silver_website_session.parquet'
""")

by_date = duckdb.sql("""
    SELECT
        session_date,
        COUNT(*) AS total_sessions
    FROM 'silver_website_session.parquet'
    GROUP BY session_date
    ORDER BY session_date
""")

by_store = duckdb.sql("""
    SELECT
        store_id,
        COUNT(*) AS total_sessions
    FROM 'silver_website_session.parquet'
    GROUP BY store_id
""")

by_purchase = duckdb.sql("""
    SELECT
        session_purchase_made,
        COUNT(*) AS total_sessions
    FROM 'silver_website_session.parquet'
    GROUP BY session_purchase_made
""")

duration_by_device = duckdb.sql("""
    SELECT
        device_type,
        AVG(session_duration_minutes) AS avg_duration_minutes
    FROM 'silver_website_session.parquet'
    GROUP BY device_type
""")

from_silver = duckdb.sql("""
    SELECT *
    FROM 'silver_website_session.parquet'
""")

st.subheader("Session Summary")
st.table(summary)

st.subheader("Sessions Over Time")
st.line_chart(by_date, x="session_date", y="total_sessions")

st.subheader("Sessions by Store")
st.bar_chart(by_store, x="store_id", y="total_sessions")

st.subheader("Sessions by Purchase Status")
st.bar_chart(by_purchase, x="session_purchase_made", y="total_sessions")

st.subheader("Average Session Duration by Device")
st.bar_chart(duration_by_device, x="device_type", y="avg_duration_minutes")

if st.checkbox("Show Silver Data"):
    st.subheader("Silver Data")
    st.dataframe(from_silver)