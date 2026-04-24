import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

def generate_data(num_records=200, output_file='data/sample_transactions.csv'):
    np.random.seed(42)
    random.seed(42)

    categories_income = ['Salary', 'Freelance', 'Dividend']
    categories_expense = ['Food & Dining', 'Transport', 'Shopping', 'Utilities', 'Entertainment', 'Health', 'Rent']
    accounts = ['HDFC Bank', 'SBI Bank', 'Credit Card', 'Cash']

    # Weights for more realistic distribution
    cat_weights_expense = [0.3, 0.15, 0.15, 0.1, 0.05, 0.05, 0.2]

    data = []
    start_date = datetime(2023, 1, 1)

    for _ in range(num_records):
        date = start_date + timedelta(days=random.randint(0, 365))
        
        # 15% chance of income, 85% expense
        is_income = random.random() < 0.15
        
        if is_income:
            category = random.choices(categories_income, weights=[0.8, 0.15, 0.05])[0]
            amount = round(random.uniform(5000, 50000), 2)
            desc = f"Received {category}"
        else:
            category = random.choices(categories_expense, weights=cat_weights_expense)[0]
            if category == 'Rent':
                amount = round(random.uniform(10000, 25000), 2)
            elif category == 'Utilities':
                amount = round(random.uniform(1000, 5000), 2)
            else:
                amount = round(random.uniform(100, 3000), 2)
            
            # Make the description slightly messy for categorization test
            desc_variations = [f"Paid for {category} at store", f"UPI txn - {category}", category.lower() + " bill", f"transfer to {category} merchant"]
            desc = random.choice(desc_variations)

        account = random.choice(accounts)

        # Introduce some dirty data randomly
        if random.random() < 0.02:
            amount = np.nan # Missing amount
        if random.random() < 0.02:
            desc = "" # Missing description

        data.append([date.strftime('%Y-%m-%d'), desc, amount, account])

    df = pd.DataFrame(data, columns=['Date', 'Description', 'Amount', 'Account'])
    
    # Introduce duplicates
    if num_records > 10:
        dupes = df.sample(n=5)
        df = pd.concat([df, dupes], ignore_index=True)
        
    df = df.sample(frac=1).reset_index(drop=True)
    
    os.makedirs('data', exist_ok=True)
    df.to_csv(output_file, index=False)
    print(f"Generated {len(df)} records in {output_file}")

if __name__ == '__main__':
    generate_data()
