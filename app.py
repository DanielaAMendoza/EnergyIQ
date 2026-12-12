import streamlit as st

st.set_page_config(
    page_title="EnergyIQ",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ EnergyIQ")
st.subheader("Electricity Consumption Analytics | 2025–2026")

st.write(
    "Welcome to EnergyIQ! This application analyzes "
    "electricity consumption and costs across two apartments."
)

st.success("EnergyIQ is running successfully!")


import pandas as pd

st.divider()

st.header("📊 Electricity Data")

# Connect to Excel workbook
file_path = "Electricity Data (2025 - 2026).xlsx"

# Read available worksheets
excel_file = pd.ExcelFile(file_path)

# Allow users to select a worksheet
selected_sheet = st.selectbox(
    "Select an Apartment",
    excel_file.sheet_names
)

# Load the selected worksheet
df = pd.read_excel(
    file_path,
    sheet_name=selected_sheet
)

# Display electricity data
st.subheader("Electricity Billing Records")

st.dataframe(
    df,
    use_container_width=True
)

st.success("Excel data connected successfully!")

import plotly.express as px

# Prepare electricity data
df["Bill Date"] = pd.to_datetime(df["Bill Date"])

df["Year"] = df["Bill Date"].dt.year
df["Month"] = df["Bill Date"].dt.month

# Dashboard title
st.divider()
st.header("⚡ Electricity Analytics Dashboard")

# Calculate key metrics
total_usage = df["Energy Usage (kWh)"].sum()
total_cost = df["Amount"].sum()

average_cost = (
    total_cost / total_usage
    if total_usage > 0 else 0
)

# KPI cards
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Total Electricity Consumption",
        value=f"{total_usage:,.0f} kWh"
    )

with col2:
    st.metric(
        label="Total Electricity Cost",
        value=f"${total_cost:,.2f}"
    )

with col3:
    st.metric(
        label="Effective Cost per kWh",
        value=f"${average_cost:.3f}"
    )

# Aggregate monthly electricity data
monthly_data = (
    df.groupby(["Year", "Month"], as_index=False)
    .agg({
        "Energy Usage (kWh)": "sum",
        "Amount": "sum"
    })
)

monthly_data["Year"] = monthly_data["Year"].astype(str)

# Electricity consumption chart
st.subheader("📈 Electricity Consumption Trends")

fig_usage = px.line(
    monthly_data,
    x="Month",
    y="Energy Usage (kWh)",
    color="Year",
    markers=True,
    title="Monthly Electricity Consumption: 2025 vs 2026",
    labels={
        "Month": "Billing Month",
        "Energy Usage (kWh)": "Electricity Consumption (kWh)",
        "Year": "Year"
    }
)

fig_usage.update_xaxes(
    tickmode="array",
    tickvals=list(range(1, 13)),
    ticktext=[
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    ]
)

st.plotly_chart(
    fig_usage,
    use_container_width=True
)

# Electricity cost chart
st.subheader("💰 Electricity Cost Trends")

fig_cost = px.bar(
    monthly_data,
    x="Month",
    y="Amount",
    color="Year",
    barmode="group",
    title="Monthly Electricity Costs: 2025 vs 2026",
    labels={
        "Month": "Billing Month",
        "Amount": "Electricity Cost ($)",
        "Year": "Year"
    }
)

fig_cost.update_xaxes(
    tickmode="array",
    tickvals=list(range(1, 13)),
    ticktext=[
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    ]
)

st.plotly_chart(
    fig_cost,
    use_container_width=True
)

