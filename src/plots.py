import plotly.express as px
import plotly.graph_objects as go
from src.analyze import category_wise_spending, monthly_trends

def plot_monthly_trends(df):
    """
    Generates a line chart for Monthly Income vs Expense.
    """
    trends = monthly_trends(df)
    if trends.empty:
        return None
        
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=trends['Month-Year'], y=trends['Income'], mode='lines+markers', name='Income', line=dict(color='green')))
    fig.add_trace(go.Scatter(x=trends['Month-Year'], y=trends['Expense'], mode='lines+markers', name='Expense', line=dict(color='red')))
    
    fig.update_layout(title="Monthly Income vs Expense Trend", xaxis_title="Month", yaxis_title="Amount", template="plotly_white")
    return fig

def plot_category_donut(df):
    """
    Generates a donut chart showing the split of expenses by category.
    """
    cat_spend = category_wise_spending(df)
    if cat_spend.empty:
        return None
        
    fig = px.pie(cat_spend, values='Amount', names='Category', hole=0.4, title="Expense Distribution by Category")
    fig.update_traces(textinfo='percent+label')
    return fig

def plot_category_bar(df):
    """
    Generates a bar chart for category-wise spending.
    """
    cat_spend = category_wise_spending(df)
    if cat_spend.empty:
        return None
        
    fig = px.bar(cat_spend, x='Category', y='Amount', text_auto='.2s', title="Total Spend per Category", color='Amount', color_continuous_scale='Reds')
    return fig

def plot_budget_vs_actual(budget_df):
    """
    Generates a grouped bar chart comparing Budget vs Actual Spend.
    """
    if budget_df is None or budget_df.empty:
        return None
        
    fig = go.Figure()
    fig.add_trace(go.Bar(x=budget_df['Category'], y=budget_df['Budget'], name='Budget', marker_color='blue'))
    fig.add_trace(go.Bar(x=budget_df['Category'], y=budget_df['Actual Spend'], name='Actual', marker_color='orange'))
    
    fig.update_layout(barmode='group', title="Budget vs Actual Spend", xaxis_title="Category", yaxis_title="Amount")
    return fig
