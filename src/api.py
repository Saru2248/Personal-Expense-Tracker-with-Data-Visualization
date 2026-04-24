from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import os
from datetime import datetime

from src.ingest import load_and_clean_data
from src.categorize import categorize_dataframe, rule_based_categorize
from src.analyze import calculate_kpis, category_wise_spending, monthly_trends
from src.budget import set_budget, check_budget_status, get_budgets
from src.report import export_to_excel
from src.models import get_engine, init_db, get_session, Transaction, Category

app = FastAPI(title="Expense Tracker API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory dataframe for the session
GLOBAL_DF = None

# Initialize SQLite Database
engine = get_engine()
init_db(engine)

def get_current_data():
    global GLOBAL_DF
    if GLOBAL_DF is None:
        # Load sample data by default if no file is uploaded
        sample_path = "data/sample_transactions.csv"
        if os.path.exists(sample_path):
            raw_df = load_and_clean_data(sample_path)
            GLOBAL_DF = categorize_dataframe(raw_df)
        else:
            return None
    return GLOBAL_DF

@app.post("/api/upload")
async def upload_csv(file: UploadFile = File(...)):
    global GLOBAL_DF
    os.makedirs('data', exist_ok=True)
    temp_path = f"data/temp_{file.filename}"
    
    with open(temp_path, "wb") as f:
        f.write(await file.read())
        
    try:
        raw_df = load_and_clean_data(temp_path)
        GLOBAL_DF = categorize_dataframe(raw_df)
        return {"message": "File processed successfully!"}
    except Exception as e:
        return JSONResponse(status_code=400, content={"error": str(e)})

class TransactionInput(BaseModel):
    date: str
    description: str
    amount: float
    account: str

@app.post("/api/transactions")
async def add_transaction(txn: TransactionInput):
    global GLOBAL_DF
    if GLOBAL_DF is None:
        get_current_data()
        
    if GLOBAL_DF is None:
        GLOBAL_DF = pd.DataFrame(columns=['Date', 'Description', 'Amount', 'Account', 'Category'])
        
    category = rule_based_categorize(txn.description)
    
    new_row = pd.DataFrame([{
        'Date': pd.to_datetime(txn.date).date(),
        'Description': txn.description,
        'Amount': float(txn.amount),
        'Account': txn.account,
        'Category': category
    }])
    
    if GLOBAL_DF.empty:
        GLOBAL_DF = new_row
    else:
        GLOBAL_DF = pd.concat([GLOBAL_DF, new_row], ignore_index=True)
        
    # Persist to CSV
    csv_path = "data/sample_transactions.csv"
    if os.path.exists(csv_path):
        append_df = pd.DataFrame([{
            'Date': txn.date,
            'Description': txn.description,
            'Amount': txn.amount,
            'Account': txn.account
        }])
        append_df.to_csv(csv_path, mode='a', header=False, index=False)
        
    # Persist to SQLite Database
    try:
        session = get_session(engine)
        db_txn = Transaction(
            date=pd.to_datetime(txn.date).date(),
            description=txn.description,
            amount=float(txn.amount),
            account=txn.account
        )
        session.add(db_txn)
        session.commit()
        session.close()
    except Exception as db_err:
        print(f"SQLite Error: {db_err}")
        
    return {"message": "Transaction added", "category": category}

@app.get("/api/dashboard")
def get_dashboard_data():
    df = get_current_data()
    if df is None:
        return JSONResponse(status_code=404, content={"error": "No data available. Please upload a CSV."})
        
    # KPIs
    kpis = calculate_kpis(df)
    
    # Category Spend for Donut Chart
    cat_spend = category_wise_spending(df)
    category_labels = cat_spend['Category'].tolist()
    category_values = cat_spend['Amount'].tolist()
    
    # Monthly Trends for Line Chart
    trends = monthly_trends(df)
    trend_labels = trends['Month-Year'].tolist()
    trend_income = trends['Income'].tolist()
    trend_expense = trends['Expense'].tolist()
    
    # Recent Transactions (Top 10)
    recent_txns = df.sort_values(by='Date', ascending=False).head(10)
    # Convert date to string for JSON serialization
    recent_txns['Date'] = recent_txns['Date'].astype(str)
    transactions = recent_txns.to_dict(orient="records")
    
    return {
        "kpis": kpis,
        "charts": {
            "categories": {
                "labels": category_labels,
                "values": category_values
            },
            "trends": {
                "labels": trend_labels,
                "income": trend_income,
                "expense": trend_expense
            }
        },
        "transactions": transactions
    }

class BudgetInput(BaseModel):
    category: str
    amount: float

@app.post("/api/budgets")
async def add_budget(budget: BudgetInput):
    set_budget(budget.category, budget.amount)
    return {"message": f"Budget for {budget.category} set to {budget.amount}"}

@app.get("/api/budgets")
def get_budgets_data():
    df = get_current_data()
    if df is None:
        return JSONResponse(status_code=404, content={"error": "No data available."})
    
    budgets = get_budgets()
    if not budgets:
        return {"status": []}
        
    budget_df = check_budget_status(df)
    return {"status": budget_df.to_dict(orient="records")}

@app.get("/api/export")
def export_data():
    df = get_current_data()
    if df is None or df.empty:
        return JSONResponse(status_code=404, content={"error": "No data available to export."})
    
    report_path = export_to_excel(df)
    return FileResponse(path=report_path, filename="Expense_Report.xlsx", media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

@app.delete("/api/data")
def delete_all_data():
    global GLOBAL_DF
    GLOBAL_DF = None
    
    csv_path = "data/sample_transactions.csv"
    if os.path.exists(csv_path):
        os.remove(csv_path)
        
    try:
        session = get_session(engine)
        session.query(Transaction).delete()
        session.commit()
        session.close()
    except Exception as e:
        pass
        
    # Also clear budgets
    from src.budget import BUDGETS
    BUDGETS.clear()
    
    return {"message": "All data cleared successfully."}

# Mount the frontend directory to serve static HTML, CSS, JS
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
