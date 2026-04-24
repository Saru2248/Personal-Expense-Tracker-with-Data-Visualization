import pandas as pd
import re

# Rule-based categorization dictionary
# Key: Category Name, Value: List of keywords
CATEGORY_RULES = {
    "Salary": ["salary", "payroll", "stipend"],
    "Freelance": ["freelance", "contract"],
    "Dividend": ["dividend", "interest"],
    "Food & Dining": ["food", "dining", "zomato", "swiggy", "restaurant", "cafe", "coffee", "pizza", "burger", "mcdonald", "kfc"],
    "Transport": ["transport", "uber", "ola", "rapido", "metro", "bus", "train", "fuel", "petrol"],
    "Shopping": ["shopping", "amazon", "flipkart", "myntra", "store", "mall", "clothes"],
    "Utilities": ["utility", "utilities", "electricity", "water", "internet", "wifi", "broadband", "mobile recharge", "bill"],
    "Entertainment": ["entertainment", "movie", "netflix", "prime", "cinema", "theatre", "spotify"],
    "Health": ["health", "hospital", "pharmacy", "clinic", "medicine", "doctor"],
    "Rent": ["rent", "lease"],
}

def rule_based_categorize(description):
    """
    Categorizes a transaction based on its description using predefined keyword rules.
    Returns 'Uncategorized' if no match is found.
    """
    if not isinstance(description, str):
        return "Uncategorized"
    
    desc_lower = description.lower()
    
    for category, keywords in CATEGORY_RULES.items():
        for keyword in keywords:
            if re.search(r'\b' + re.escape(keyword) + r'\b', desc_lower):
                return category
                
    return "Uncategorized"

def categorize_dataframe(df, description_col="Description"):
    """
    Applies categorization to an entire dataframe.
    """
    df = df.copy()
    if description_col in df.columns:
        df['Category'] = df[description_col].apply(rule_based_categorize)
    else:
        df['Category'] = "Uncategorized"
    return df
