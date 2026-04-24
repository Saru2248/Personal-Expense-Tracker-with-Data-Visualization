import pandas as pd
import numpy as np

def load_and_clean_data(file_path):
    """
    Loads CSV data, maps flexible columns to standard format,
    cleans missing values, formats dates, and removes duplicates.
    """
    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        raise Exception(f"Error loading file: {e}")

    # Flexible column mapping (trying to find standard columns)
    col_mapping = {
        'date': 'Date',
        'desc': 'Description', 'description': 'Description', 'particulars': 'Description',
        'amount': 'Amount', 'amt': 'Amount', 'value': 'Amount',
        'account': 'Account', 'acc': 'Account', 'bank': 'Account'
    }
    
    # Rename columns based on mapping (case insensitive)
    df.columns = [col_mapping.get(str(col).lower(), col) for col in df.columns]

    # Required columns check
    required_cols = ['Date', 'Description', 'Amount', 'Account']
    missing_cols = [col for col in required_cols if col not in df.columns]
    
    if missing_cols:
        # If standard columns are missing, we might need manual mapping or fail gracefully.
        raise ValueError(f"Missing required columns. Expected: {required_cols}. Missing: {missing_cols}")

    # --- Data Cleaning ---

    # 1. Drop completely empty rows
    df.dropna(how='all', inplace=True)

    # 2. Handle missing dates by dropping them (can't analyze without date)
    df.dropna(subset=['Date'], inplace=True)

    # 3. Handle missing amounts by dropping them (can't track without amount)
    df.dropna(subset=['Amount'], inplace=True)

    # 4. Fill missing descriptions with "Unknown"
    df['Description'] = df['Description'].fillna("Unknown")
    df['Description'] = df['Description'].astype(str).str.strip()

    # 5. Fill missing accounts with "Unknown Account"
    df['Account'] = df['Account'].fillna("Unknown Account")
    df['Account'] = df['Account'].astype(str).str.strip()

    # 6. Convert Date to standard datetime
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df.dropna(subset=['Date'], inplace=True) # Drop if date conversion failed
    df['Date'] = df['Date'].dt.date # Keep only date part

    # 7. Convert Amount to numeric, remove any non-numeric characters if it was string
    if df['Amount'].dtype == object:
        df['Amount'] = df['Amount'].replace({r'[^\d.-]': ''}, regex=True)
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
    df.dropna(subset=['Amount'], inplace=True)

    # 8. Remove duplicates
    df.drop_duplicates(inplace=True)

    return df
