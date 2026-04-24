import pandas as pd
import pytest
from src.categorize import categorize_dataframe, rule_based_categorize
from src.analyze import calculate_kpis

@pytest.fixture
def sample_df():
    data = {
        'Date': ['2023-01-01', '2023-01-05', '2023-01-10', '2023-01-15'],
        'Description': ['Monthly Salary', 'Zomato food order', 'Uber ride', 'Amazon shopping'],
        'Amount': [50000, 500, 300, 2000],
        'Account': ['Bank', 'Card', 'Cash', 'Card']
    }
    return pd.DataFrame(data)

def test_rule_based_categorize():
    assert rule_based_categorize("monthly salary credit") == "Salary"
    assert rule_based_categorize("zomato delivery") == "Food & Dining"
    assert rule_based_categorize("random unidentifiable text") == "Uncategorized"

def test_categorize_dataframe(sample_df):
    cat_df = categorize_dataframe(sample_df)
    assert 'Category' in cat_df.columns
    assert cat_df.loc[0, 'Category'] == 'Salary'
    assert cat_df.loc[1, 'Category'] == 'Food & Dining'
    assert cat_df.loc[2, 'Category'] == 'Transport'
    assert cat_df.loc[3, 'Category'] == 'Shopping'

def test_calculate_kpis(sample_df):
    cat_df = categorize_dataframe(sample_df)
    kpis = calculate_kpis(cat_df)
    
    assert kpis['Total Income'] == 50000
    assert kpis['Total Expense'] == 2800  # 500 + 300 + 2000
    assert kpis['Net Savings'] == 47200
    assert kpis['Savings Rate (%)'] == 94.4
