
import sqlite3
import pandas as pd
import streamlit as st
import plotly.express as px

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="SecureCheck Analytics",
    page_icon="🚔",
    layout="wide"
)

st.title("🚔 SecureCheck")
st.subheader("Traffic Stop Analytics Dashboard")

# =====================================
# LOAD DATABASE
# =====================================

@st.cache_data
def load_data():
    conn = sqlite3.connect("securecheck.db")
    df = pd.read_sql_query("SELECT * FROM traffic_stops", conn)
    conn.close()

    df["stop_date"] = pd.to_datetime(df["stop_date"], errors="coerce")
    return df

df = load_data()

# =====================================
# SIDEBAR FILTERS
# =====================================

st.sidebar.header("Dashboard Filters")

countries = sorted(df["country_name"].dropna().unique())
selected_countries = st.sidebar.multiselect(
    "Select Country",
    countries,
    default=countries
)

violations = sorted(df["violation"].dropna().unique())
selected_violations = st.sidebar.multiselect(
    "Select Violation",
    violations,
    default=violations
)

genders = sorted(df["driver_gender"].dropna().unique())
selected_genders = st.sidebar.multiselect(
    "Select Driver Gender",
    genders,
    default=genders
)

# Apply filters
filtered_df = df[
    (df["country_name"].isin(selected_countries)) &
    (df["violation"].isin(selected_violations)) &
    (df["driver_gender"].isin(selected_genders))
].copy()

# =====================================
# KPI METRICS
# =====================================

total_stops = len(filtered_df)

total_arrests = int(filtered_df["is_arrested"].sum())

total_searches = int(filtered_df["search_conducted"].sum())

drug_stops = int(filtered_df["drugs_related_stop"].sum())

arrest_rate = (
    total_arrests / total_stops * 100
    if total_stops > 0 else 0
)

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Stops", f"{total_stops:,}")
col2.metric("Total Arrests", f"{total_arrests:,}")
col3.metric("Searches", f"{total_searches:,}")
col4.metric("Drug-related Stops", f"{drug_stops:,}")
col5.metric("Arrest Rate", f"{arrest_rate:.2f}%")

st.divider()

if filtered_df.empty:
    st.warning("No records match the selected filters.")
    st.stop()

# =====================================
# TRAFFIC STOPS OVER TIME
# =====================================

st.header("1. Traffic Stop Trends")

daily_stops = (
    filtered_df.groupby("stop_date")
    .size()
    .reset_index(name="total_stops")
)

fig = px.line(
    daily_stops,
    x="stop_date",
    y="total_stops",
    title="Daily Traffic Stops"
)

st.plotly_chart(fig, use_container_width=True)

# =====================================
# VIOLATION ANALYSIS
# =====================================

st.header("2. Violation Analysis")

violation_data = (
    filtered_df.groupby("violation")
    .size()
    .reset_index(name="total_stops")
    .sort_values("total_stops", ascending=False)
)

fig = px.bar(
    violation_data,
    x="violation",
    y="total_stops",
    title="Traffic Stops by Violation",
    text="total_stops"
)

st.plotly_chart(fig, use_container_width=True)

# =====================================
# ARREST ANALYSIS
# =====================================

st.header("3. Arrest Analysis")

arrest_data = (
    filtered_df.groupby("violation")
    .agg(
        total_stops=("is_arrested", "count"),
        total_arrests=("is_arrested", "sum")
    )
    .reset_index()
)

arrest_data["arrest_rate"] = (
    arrest_data["total_arrests"] /
    arrest_data["total_stops"] * 100
)

fig = px.bar(
    arrest_data,
    x="violation",
    y="arrest_rate",
    title="Arrest Percentage by Violation",
    text="arrest_rate"
)

st.plotly_chart(fig, use_container_width=True)

# =====================================
# SEARCH ANALYSIS
# =====================================

st.header("4. Search Analysis")

search_data = (
    filtered_df["search_status"]
    .value_counts()
    .reset_index()
)

search_data.columns = ["search_status", "total_records"]

fig = px.pie(
    search_data,
    names="search_status",
    values="total_records",
    title="Search Status Distribution",
    hole=0.4
)

st.plotly_chart(fig, use_container_width=True)

# =====================================
# HOURLY ANALYSIS
# =====================================

st.header("5. Hourly Traffic Analysis")

hourly_data = (
    filtered_df.groupby("stop_hour")
    .size()
    .reset_index(name="total_stops")
    .sort_values("stop_hour")
)

fig = px.bar(
    hourly_data,
    x="stop_hour",
    y="total_stops",
    title="Traffic Stops by Hour"
)

st.plotly_chart(fig, use_container_width=True)

# =====================================
# AGE GROUP ANALYSIS
# =====================================

st.header("6. Driver Age Analysis")

filtered_df["age_group"] = pd.cut(
    filtered_df["driver_age"],
    bins=[-1, 17, 25, 40, 60, float("inf")],
    labels=["Under 18", "18-25", "26-40", "41-60", "Above 60"]
)

age_data = (
    filtered_df.groupby("age_group", observed=False)
    .size()
    .reset_index(name="total_stops")
)

fig = px.bar(
    age_data,
    x="age_group",
    y="total_stops",
    title="Traffic Stops by Driver Age Group"
)

st.plotly_chart(fig, use_container_width=True)

# =====================================
# DATA QUALITY SUMMARY
# =====================================

st.header("7. Data Quality Monitoring")

quality_col1, quality_col2, quality_col3 = st.columns(3)

quality_col1.metric(
    "Missing Search Types",
    f"{filtered_df['search_type'].isna().sum():,}"
)

quality_col2.metric(
    "Suspicious Driver Ages",
    f"{filtered_df['invalid_driver_age'].sum():,}"
)

quality_col3.metric(
    "Duplicate Records Flagged",
    f"{filtered_df['duplicate_record'].sum():,}"
)

# =====================================
# DATA PREVIEW
# =====================================

with st.expander("View filtered dataset"):
    st.dataframe(filtered_df, use_container_width=True)

st.caption(
    "SecureCheck | Descriptive analytics only. "
    "Observed associations should not be interpreted as causation."
)
use_container_width=True
width="stretch"
# Arrest Rate by Violation

arrest_by_violation = (
    filtered_df.groupby("violation")
    .agg(
        total_stops=("is_arrested", "count"),
        total_arrests=("is_arrested", "sum")
    )
    .reset_index()
)

arrest_by_violation["arrest_rate"] = (
    arrest_by_violation["total_arrests"]
    / arrest_by_violation["total_stops"] * 100
)

fig = px.bar(
    arrest_by_violation,
    x="violation",
    y="arrest_rate",
    title="Arrest Rate by Violation",
    text_auto=".2f"
)

fig.update_traces(
    texttemplate="%{y:.2f}%",
    hovertemplate="%{x}<br>Arrest Rate: %{y:.2f}%<extra></extra>"
)

fig.update_layout(yaxis_title="Arrest Rate (%)")

st.plotly_chart(fig, width="stretch")