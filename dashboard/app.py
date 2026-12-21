import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Forest Fire Analytics Dashboard",
    page_icon="🌲",
    layout="wide"
)

# Load data
df = pd.read_csv("data/forestfires_processed.csv")
monthly = pd.read_csv("data/monthly_analysis.csv")
predictions = pd.read_csv("data/dashboard_predictions.csv")
importance = pd.read_csv("data/feature_importance.csv")
model_comparison = pd.read_csv("data/model_comparison.csv")

st.title("Forest Fire Analytics Dashboard")
st.caption("Forest Management and Fire Prevention | Montesinho Natural Park, Portugal")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

months = sorted(df["month"].dropna().unique().tolist())
selected_months = st.sidebar.multiselect(
    "Select Month",
    months,
    default=months
)

days = sorted(df["day"].dropna().unique().tolist())
selected_days = st.sidebar.multiselect(
    "Select Day",
    days,
    default=days
)

filtered_df = df[
    df["month"].isin(selected_months) &
    df["day"].isin(selected_days)
]

# KPI metrics
st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Fire Records", f"{len(filtered_df):,}")
col2.metric(
    "Total Burned Area",
    f"{filtered_df['area'].sum():,.2f} ha"
)
col3.metric(
    "Average Burned Area",
    f"{filtered_df['area'].mean():,.2f} ha"
)
col4.metric(
    "Records with Area > 0",
    f"{(filtered_df['area'] > 0).sum():,}"
)

st.divider()

# Descriptive analytics
st.subheader("Descriptive Analytics")

month_order = [
    "jan", "feb", "mar", "apr", "may", "jun",
    "jul", "aug", "sep", "oct", "nov", "dec"
]

monthly_filtered = (
    filtered_df.groupby("month")
    .agg(
        Fire_Records=("area", "count"),
        Average_Burned_Area=("area", "mean"),
        Total_Burned_Area=("area", "sum")
    )
    .reindex(month_order)
    .reset_index()
)

left, right = st.columns(2)

with left:
    fig = px.bar(
        monthly_filtered,
        x="month",
        y="Fire_Records",
        title="Number of Fire Records by Month",
        category_orders={"month": month_order}
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    fig = px.bar(
        monthly_filtered,
        x="month",
        y="Average_Burned_Area",
        title="Average Burned Area by Month",
        category_orders={"month": month_order}
    )
    st.plotly_chart(fig, use_container_width=True)

# Weather relationship
fig = px.scatter(
    filtered_df,
    x="temp",
    y="area",
    color="month",
    title="Temperature vs Burned Area",
    labels={
        "temp": "Temperature (°C)",
        "area": "Burned Area (ha)"
    }
)
st.plotly_chart(fig, use_container_width=True)

st.divider()

# Predictive analytics
st.subheader("Predictive Analytics")

st.write("Model performance comparison:")
st.dataframe(model_comparison, use_container_width=True)

fig = px.bar(
    importance.head(10).sort_values("Importance"),
    x="Importance",
    y="Feature",
    orientation="h",
    title="Top 10 Feature Importances"
)
st.plotly_chart(fig, use_container_width=True)

st.divider()

# Prescriptive analytics
st.subheader("Prescriptive Analytics")

priority_counts = (
    predictions["Priority"]
    .value_counts()
    .reindex(["High", "Medium", "Low"], fill_value=0)
    .rename_axis("Priority")
    .reset_index(name="Number of Records")
)

left, right = st.columns(2)

with left:
    fig = px.bar(
        priority_counts,
        x="Priority",
        y="Number of Records",
        title="Predicted Monitoring Priority"
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.markdown("**Monitoring recommendations**")
    st.write("- High: prioritize monitoring and prevention resources.")
    st.write("- Medium: conduct regular monitoring.")
    st.write("- Low: maintain routine monitoring.")

st.caption(
    "Priority categories are illustrative decision rules based on "
    "the 75th and 90th percentiles of training burned-area values. "
    "They are not validated operational risk levels."
)

st.subheader("Prediction Results")
st.dataframe(predictions, use_container_width=True)

st.divider()
st.subheader("Project Limitations")
st.write(
    "This analysis uses 517 historical fire records from one park "
    "between 2000 and 2003. Predictions are for recorded fire incidents "
    "and should not be interpreted as predictions of whether a fire "
    "will occur. Results require further validation before operational use."
)
