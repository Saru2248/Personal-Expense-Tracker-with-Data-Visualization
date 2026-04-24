# 💰 Personal Expense Tracker with Data Visualization

## 🚀 Overview

A production-style **Personal Expense Tracker** built using Python to simulate a real-world financial analytics system.

This application enables users to ingest raw transaction data, automatically clean and categorize it, and generate meaningful financial insights through an interactive dashboard.

Unlike basic trackers, this project focuses on **data pipelines, analytics, and decision-making insights**, making it suitable for **data science and backend-focused roles**.

---

## 🎯 Key Highlights

* End-to-end **data pipeline** (ingestion → processing → storage → analytics → visualization)
* Automated **transaction categorization engine**
* **KPI-driven analysis** (Income, Expense, Savings, Savings Rate)
* **Budget tracking system** with overspending alerts
* Interactive **Streamlit dashboard**
* Exportable **multi-sheet Excel reports**
* Modular and scalable architecture

---

## 🧠 Problem Statement

Most expense tracking tools only show raw data or basic summaries.

This system goes further by:

* Structuring messy financial data
* Extracting meaningful insights
* Enabling better financial decisions

---

## ⚙️ Tech Stack

| Layer           | Technology         |
| --------------- | ------------------ |
| Language        | Python 3.11+       |
| Data Processing | pandas, numpy      |
| Visualization   | plotly, matplotlib |
| UI              | Streamlit          |
| Database        | SQLite             |
| Testing         | pytest             |
| Export          | openpyxl           |

---

## 🏗️ System Architecture

```text
CSV / Manual Input
        ↓
Data Cleaning & Validation
        ↓
Categorization Engine
        ↓
SQLite Database
        ↓
Analysis Engine (KPIs, Trends)
        ↓
Visualization Layer
        ↓
Streamlit Dashboard
        ↓
Report Export (Excel)
```

---

## 📂 Project Structure

```text
expense-tracker/
│── data/                     # Input datasets
│── db/                       # SQLite database
│── reports/                  # Generated reports
│── src/
│   ├── ingest.py             # Data ingestion & cleaning
│   ├── categorize.py         # Categorization engine
│   ├── models.py             # Database schema
│   ├── analyze.py            # KPI & analytics logic
│   ├── budget.py             # Budget tracking system
│   ├── report.py             # Excel report generation
│   ├── plots.py              # Visualization logic
│   └── app_streamlit.py      # Dashboard UI
│── tests/                    # Unit tests
│── requirements.txt
│── pytest.ini
└── README.md
```

---

## 🔄 Workflow

1. Upload CSV or use synthetic dataset
2. Clean and standardize data
3. Automatically categorize transactions
4. Store in SQLite database
5. Perform financial analysis
6. Visualize insights
7. Export reports

---

## 📊 Features

### 📥 Data Ingestion

* Flexible CSV parsing
* Handles inconsistent column names
* Supports synthetic and real data

### 🧹 Data Cleaning

* Missing value handling
* Date normalization
* Duplicate removal

### 🏷️ Categorization Engine

* Rule-based keyword matching
* Extendable for ML models

### 📈 Financial Analytics

* Total Income / Expense
* Net Savings
* Savings Rate
* Category-wise spend
* Monthly trends

### 💸 Budget Tracking

* Category-level budget setting
* Overspending detection
* Alert generation

### 📊 Visualization

* Monthly trend line chart
* Category-wise donut chart
* Bar charts for spending comparison
* Budget vs actual analysis

### 📤 Reporting

* Multi-sheet Excel export
* Raw + aggregated data

### 🖥️ Dashboard

* Built with Streamlit
* Interactive and user-friendly
* Real-time insights

---

## ▶️ How to Run

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. (Optional) Generate Sample Data

```bash
python data/generate_sample_data.py
```

### 3. Launch Dashboard

```bash
streamlit run src/app_streamlit.py
```

### 4. Run Tests

```bash
pytest
```

---

## 🧪 Testing

* Unit tests implemented using pytest
* Covers ingestion and analysis logic
* Ensures data integrity and correctness

---

## 📌 Key Design Decisions

### Why SQLite?

* Lightweight and easy to integrate
* No external setup required
* Suitable for local analytics applications

### Why Streamlit?

* Rapid development for data applications
* Eliminates frontend complexity
* Seamless integration with Python ecosystem

### Why Rule-Based Categorization?

* Simple and interpretable
* Works well for structured transaction descriptions
* Can be extended to ML-based models

---

## 🚧 Limitations

* Rule-based categorization may fail on unseen patterns
* No real-time bank API integration
* Limited scalability beyond local usage

---

## 🔮 Future Improvements

* Machine Learning-based categorization (Naive Bayes / NLP)
* OCR-based receipt scanning
* Real-time transaction ingestion APIs
* Multi-user authentication system
* Mobile application interface
* Automated alerts & notifications

---

## 💼 Interview Talking Points

* Built an end-to-end **data pipeline**
* Designed modular architecture for scalability
* Handled messy real-world data formats
* Implemented analytics-driven decision system
* Developed interactive dashboard without frontend frameworks

---



---


---

## ⭐ Final Note

This project demonstrates practical skills in:

* Data Engineering
* Data Analysis
* Backend Development
* Dashboarding

It is designed to reflect **real-world financial analytics workflows**, not just academic implementation.
