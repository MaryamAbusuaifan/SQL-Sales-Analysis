# SQL-Based Analysis of Product Sales

## 📌 Project Overview
This project performs SQL-based analysis of product sales using the Chinook SQLite database.  
The objective is to extract meaningful business insights from a relational database using SQL queries integrated with Python.

The analysis covers product performance, regional revenue distribution, monthly trends, and customer behavior.

---

## 🗄 Dataset

This project uses the **Chinook SQLite Database**, a sample relational database representing a digital media store.

Main tables used in this analysis:
- Customers
- Invoices
- InvoiceLine
- Tracks
- Albums
- Artists

The relational structure enables multi-table JOIN analysis and aggregation-based insights.

---

## 🛠 Tools & Technologies

- Python
- SQLite
- Pandas
- Matplotlib

---

## 📊 Business Questions Answered

### 1️⃣ Top-Selling Products
- Which products generate the highest sales volume?
- Which products generate the highest revenue?

### 2️⃣ Revenue by Region
- Which countries contribute the most to total revenue?

### 3️⃣ Monthly Revenue Performance
- Is revenue stable over time?
- Are there seasonal spikes or drops?

### 4️⃣ Top Customers
- Who are the highest-value customers?

### 5️⃣ Revenue Ranking (Window Function)
- How do countries rank in revenue using SQL `RANK()`?

---

## 🧠 SQL Concepts Demonstrated

- SELECT statements
- INNER JOIN operations
- GROUP BY and Aggregations (SUM)
- ORDER BY
- Subqueries
- Window Functions (`RANK()`)

---

## 🔍 Key Business Insights

- The United States is the primary revenue driver, significantly outperforming other regions.
- Revenue remains generally stable over time with occasional spikes.
- Customer spending is diversified — no single dominant buyer.
- Product sales are evenly distributed, indicating balanced demand.

---

## 📋 Sample Results

### Top 3 Countries by Revenue

| Country | Total Revenue |
|----------|--------------|
| USA | 523.06 |
| Canada | 303.96 |
| France | 195.10 |

### Top 3 Customers by Revenue

| Customer | Country | Total Revenue |
|-----------|----------|--------------|
| Helena Holý | Czech Republic | 49.62 |
| Richard Cunningham | USA | 47.62 |
| Luis Rojas | Chile | 46.62 |

---

## 📈 Monthly Revenue Visualization

![Monthly Revenue Trend](monthly_revenue_trend.png)

The visualization shows stable revenue trends with occasional peaks and dips.

---

## ▶ How to Run the Project

### 1️⃣ Clone the repository

```bash
git clone https://github.com/MaryamAbusuaifan/SQL-Sales-Analysis.git
cd SQL-Sales-Analysis
```

### 2️⃣ Install required libraries

```bash
pip install pandas matplotlib
```

### 3️⃣ Run the analysis

```bash
python analysis.py
```

---

## 📁 Project Structure

```bash
SQL-Sales-Analysis/
│
├── analysis.py
├── Chinook.db
├── monthly_revenue_trend.png
└── README.md
```
---

## 🎯 Skills Demonstrated

- SQL-based Data Analysis
- Relational Database Querying
- Multi-table JOIN Operations
- Aggregations & Window Functions
- Business Insight Extraction
- Data Visualization with Python
- Clean Code Documentation

---
