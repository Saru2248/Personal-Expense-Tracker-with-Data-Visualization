import pandas as pd

# In-memory dictionary for simplicity, can be connected to SQLite DB
# Example: {'Food & Dining': 15000, 'Transport': 5000}
BUDGETS = {}

def set_budget(category, amount):
    """Sets a monthly budget for a specific category."""
    BUDGETS[category] = amount

def get_budgets():
    """Returns all set budgets."""
    return BUDGETS

def check_budget_status(df, month_year=None):
    """
    Compares actual spending against budgets for a given month-year (YYYY-MM).
    If month_year is None, aggregates all time (useful for testing, but typically done per month).
    """
    df = df.copy()
    if month_year:
        df['Month-Year'] = pd.to_datetime(df['Date']).dt.to_period('M').astype(str)
        df = df[df['Month-Year'] == month_year]
    
    income_categories = ["Salary", "Freelance", "Dividend"]
    expense_df = df[~df['Category'].isin(income_categories)]
    
    actual_spend = expense_df.groupby('Category')['Amount'].sum().to_dict()
    
    status_report = []
    
    for category, limit in BUDGETS.items():
        spent = actual_spend.get(category, 0)
        remaining = limit - spent
        status = "Overbudget ⚠️" if remaining < 0 else "On Track ✅"
        
        status_report.append({
            "Category": category,
            "Budget": limit,
            "Actual Spend": spent,
            "Remaining": remaining,
            "Status": status
        })
        
    return pd.DataFrame(status_report)

def generate_alerts(budget_status_df):
    """
    Returns a list of alert messages for overspent categories.
    """
    if budget_status_df.empty:
        return []
    
    alerts = []
    overbudget = budget_status_df[budget_status_df['Remaining'] < 0]
    
    for _, row in overbudget.iterrows():
        alerts.append(f"ALERT: You have exceeded your budget for {row['Category']} by {-row['Remaining']:.2f}!")
        
    return alerts
