import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Real Estate Buyer Segmentation", page_icon="🏡", layout="wide")
st.title("🏡 Real Estate Buyer Segmentation & Investment Profiling")
st.caption("Interactive demonstration dashboard using illustrative sample data — not findings from the internship dataset.")

# Illustrative data created only for dashboard demonstration
buyers = pd.DataFrame({
    "Buyer ID": [f"B{i:03d}" for i in range(1, 21)],
    "Buyer Type": ["Individual", "Corporate", "Individual", "Individual", "Corporate", "Individual", "Individual", "Corporate", "Individual", "Corporate", "Individual", "Individual", "Corporate", "Individual", "Corporate", "Individual", "Individual", "Corporate", "Individual", "Corporate"],
    "Investment Goal": ["Residential", "Rental Income", "Capital Growth", "Residential", "Rental Income", "Capital Growth", "Residential", "Rental Income", "Capital Growth", "Rental Income", "Residential", "Capital Growth", "Rental Income", "Residential", "Capital Growth", "Rental Income", "Residential", "Capital Growth", "Rental Income", "Residential"],
    "Budget (EUR)": [180000, 450000, 250000, 140000, 700000, 320000, 210000, 520000, 280000, 900000, 160000, 350000, 610000, 190000, 420000, 480000, 130000, 800000, 300000, 560000],
    "Region": ["West", "Central", "East", "West", "Central", "South", "East", "West", "South", "Central", "East", "West", "Central", "South", "East", "West", "South", "Central", "West", "East"]
})

st.sidebar.header("Filters")
types = st.sidebar.multiselect("Buyer type", buyers["Buyer Type"].unique(), default=list(buyers["Buyer Type"].unique()))
regions = st.sidebar.multiselect("Region", buyers["Region"].unique(), default=list(buyers["Region"].unique()))
goals = st.sidebar.multiselect("Investment goal", buyers["Investment Goal"].unique(), default=list(buyers["Investment Goal"].unique()))
filtered = buyers[buyers["Buyer Type"].isin(types) & buyers["Region"].isin(regions) & buyers["Investment Goal"].isin(goals)]

c1, c2, c3 = st.columns(3)
c1.metric("Buyers in view", len(filtered))
c2.metric("Average budget", f"€{filtered['Budget (EUR)'].mean():,.0f}" if not filtered.empty else "—")
c3.metric("Regions represented", filtered["Region"].nunique())

if filtered.empty:
    st.info("No rows match these filters. Adjust the selections in the sidebar.")
else:
    left, right = st.columns(2)
    with left:
        fig1 = px.pie(filtered, names="Buyer Type", title="Buyer Type Breakdown", hole=0.35)
        st.plotly_chart(fig1, use_container_width=True)
    with right:
        fig2 = px.bar(filtered.groupby("Investment Goal", as_index=False).size(), x="Investment Goal", y="size", title="Investment Goals", labels={"size":"Number of buyers"})
        st.plotly_chart(fig2, use_container_width=True)
    fig3 = px.box(filtered, x="Region", y="Budget (EUR)", color="Buyer Type", title="Budget Distribution by Region")
    st.plotly_chart(fig3, use_container_width=True)
    st.subheader("Sample Buyer Records")
    st.dataframe(filtered, use_container_width=True, hide_index=True)

st.markdown("---")
st.markdown("**Demo note:** All rows and chart values are illustrative examples created for this dashboard demo. Replace with validated project data before presenting as real results.")
