import streamlit as st
import pandas as pd
import os
from src.ingest import load_and_clean_data
from src.categorize import categorize_dataframe
from src.analyze import calculate_kpis, top_categories
from src.budget import set_budget, check_budget_status, get_budgets
from src.plots import plot_monthly_trends, plot_category_donut, plot_category_bar, plot_budget_vs_actual
from src.report import export_to_excel

st.set_page_config(page_title="Expense Tracker", page_icon="💰", layout="wide")

st.title("📊 Personal Expense Tracker")
st.markdown("Monitor your spending, track budgets, and optimize your finances.")

# Sidebar for Data Upload
st.sidebar.header("1. Data Input")
uploaded_file = st.sidebar.file_uploader("Upload CSV File (Date, Description, Amount, Account)", type=["csv"])

use_sample_data = st.sidebar.button("Use Sample Data")

df = None

if uploaded_file is not None:
    # Save uploaded file temporarily
    os.makedirs('data', exist_ok=True)
    temp_path = "data/temp_upload.csv"
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    try:
        raw_df = load_and_clean_data(temp_path)
        df = categorize_dataframe(raw_df)
        st.sidebar.success("File uploaded & processed successfully!")
    except Exception as e:
        st.sidebar.error(f"Error processing file: {e}")

elif use_sample_data:
    if os.path.exists("data/sample_transactions.csv"):
        raw_df = load_and_clean_data("data/sample_transactions.csv")
        df = categorize_dataframe(raw_df)
        st.sidebar.success("Sample data loaded!")
    else:
        st.sidebar.error("Sample data not found. Please run generate_sample_data.py first.")

if df is not None:
    # --- 1. KPIs ---
    st.header("📈 Financial Summary")
    kpis = calculate_kpis(df)
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Income", f"₹ {kpis['Total Income']:,.2f}")
    col2.metric("Total Expense", f"₹ {kpis['Total Expense']:,.2f}")
    col3.metric("Net Savings", f"₹ {kpis['Net Savings']:,.2f}")
    col4.metric("Savings Rate", f"{kpis['Savings Rate (%)']}%")

    st.markdown("---")

    # --- 2. Visualizations ---
    st.header("📊 Spending Analysis")
    
    tab1, tab2, tab3 = st.tabs(["Monthly Trends", "Category Split", "Top Spends"])
    
    with tab1:
        st.plotly_chart(plot_monthly_trends(df), use_container_width=True)
        
    with tab2:
        col_a, col_b = st.columns(2)
        with col_a:
            st.plotly_chart(plot_category_donut(df), use_container_width=True)
        with col_b:
            st.plotly_chart(plot_category_bar(df), use_container_width=True)
            
    with tab3:
        st.subheader("Top Expense Categories")
        st.dataframe(top_categories(df), use_container_width=True)

    st.markdown("---")

    # --- 3. Budget System ---
    st.header("💳 Budget Management")
    
    with st.expander("Set Budgets"):
        col_c, col_d = st.columns(2)
        with col_c:
            selected_cat = st.selectbox("Select Category", df['Category'].unique())
        with col_d:
            budget_amt = st.number_input("Monthly Budget Amount", min_value=0, step=500)
            
        if st.button("Set Budget"):
            set_budget(selected_cat, budget_amt)
            st.success(f"Budget for {selected_cat} set to ₹ {budget_amt}")
            
    if get_budgets():
        budget_df = check_budget_status(df)
        st.dataframe(budget_df.style.applymap(lambda x: 'color: red' if 'Overbudget' in str(x) else 'color: green', subset=['Status']), use_container_width=True)
        st.plotly_chart(plot_budget_vs_actual(budget_df), use_container_width=True)

    st.markdown("---")

    # --- 4. Reports ---
    st.header("📄 Export Reports")
    if st.button("Generate Excel Report"):
        report_path = export_to_excel(df)
        with open(report_path, "rb") as f:
            st.download_button(
                label="Download Excel File",
                data=f,
                file_name="Expense_Report.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )

    st.markdown("---")
    st.header("📝 Raw Data Preview")
    st.dataframe(df.head(15), use_container_width=True)
else:
    st.info("👈 Please upload a CSV file or use Sample Data from the sidebar to begin.")
