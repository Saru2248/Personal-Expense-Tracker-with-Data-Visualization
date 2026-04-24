import pandas as pd
import os
from src.analyze import calculate_kpis, category_wise_spending, monthly_trends

def export_to_excel(df, output_path="reports/expense_report.xlsx"):
    """
    Exports the analyzed data into a multi-sheet Excel file.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Calculate required dataframes
    kpis = calculate_kpis(df)
    kpis_df = pd.DataFrame(list(kpis.items()), columns=['Metric', 'Value'])
    
    cat_spend = category_wise_spending(df)
    trends = monthly_trends(df)
    
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='All Transactions', index=False)
        kpis_df.to_excel(writer, sheet_name='KPIs', index=False)
        cat_spend.to_excel(writer, sheet_name='Category Summary', index=False)
        trends.to_excel(writer, sheet_name='Monthly Trends', index=False)
        
    return output_path
