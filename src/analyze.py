import pandas as pd

def calculate_kpis(df):
    """
    Computes total income, total expense, and savings.
    Assumes Income categories are 'Salary', 'Freelance', 'Dividend' based on rule set.
    """
    income_categories = ["Salary", "Freelance", "Dividend"]
    
    income = df[df['Category'].isin(income_categories)]['Amount'].sum()
    expense = df[~df['Category'].isin(income_categories)]['Amount'].sum()
    savings = income - expense
    
    return {
        "Total Income": income,
        "Total Expense": expense,
        "Net Savings": savings,
        "Savings Rate (%)": round((savings / income * 100), 2) if income > 0 else 0
    }

def category_wise_spending(df):
    """
    Returns total spent per category (excluding income).
    """
    income_categories = ["Salary", "Freelance", "Dividend"]
    expenses_df = df[~df['Category'].isin(income_categories)]
    
    cat_spend = expenses_df.groupby('Category')['Amount'].sum().reset_index()
    cat_spend = cat_spend.sort_values(by='Amount', ascending=False)
    return cat_spend

def top_categories(df, top_n=5):
    """
    Returns the top N categories where most money is spent.
    """
    return category_wise_spending(df).head(top_n)

def monthly_trends(df):
    """
    Returns monthly aggregate of income vs expense.
    """
    df = df.copy()
    df['Month-Year'] = pd.to_datetime(df['Date']).dt.to_period('M').astype(str)
    
    income_categories = ["Salary", "Freelance", "Dividend"]
    
    # Calculate Income
    income_df = df[df['Category'].isin(income_categories)]
    monthly_income = income_df.groupby('Month-Year')['Amount'].sum().reset_index(name='Income')
    
    # Calculate Expense
    expense_df = df[~df['Category'].isin(income_categories)]
    monthly_expense = expense_df.groupby('Month-Year')['Amount'].sum().reset_index(name='Expense')
    
    # Merge
    trends = pd.merge(monthly_income, monthly_expense, on='Month-Year', how='outer').fillna(0)
    trends = trends.sort_values('Month-Year')
    return trends
