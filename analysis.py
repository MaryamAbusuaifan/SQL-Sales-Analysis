# ==================================================
# SQL-Based Analysis of Product Sales
# Dataset: Chinook Database (SQLite)
# Tools Used: Python, SQLite, Pandas
# ==================================================

import sqlite3
import pandas as pd

# --------------------------------------------------
# Establish Database Connection
# Connecting to the local SQLite database file.
# --------------------------------------------------

conn = sqlite3.connect("Chinook.db")

def run_query(query, title):
    """
    Helper function to execute SQL queries
    and print results with a clear section title.
    """
    print("\n" + "="*60)
    print(title)
    print("="*60)
    df = pd.read_sql(query, conn)
    print(df)
    return df

# --------------------------------------------------
# 1️⃣ List Available Tables
# Understanding database structure before analysis.
# --------------------------------------------------

query = "SELECT name FROM sqlite_master WHERE type='table';"

df = pd.read_sql(query, conn)
print(df)

# --------------------------------------------------
# 2️⃣ Top-Selling Products (By Quantity)
# Joining Track (products) with InvoiceLine (sales)
# to calculate total units sold per track.
# --------------------------------------------------

query = """
SELECT 
    t.Name AS TrackName,
    SUM(il.Quantity) AS TotalSold
FROM InvoiceLine il
JOIN Track t ON il.TrackId = t.TrackId
GROUP BY t.TrackId
ORDER BY TotalSold DESC
LIMIT 10;
"""

df = pd.read_sql(query, conn)
print(df)

# --------------------------------------------------
# 3️⃣ Top-Selling Products (By Revenue)
# Calculating financial performance per track using:
# Quantity * UnitPrice
# --------------------------------------------------

query5 = """
SELECT 
    t.Name AS TrackName,
    SUM(il.Quantity) AS TotalSold,
    SUM(il.Quantity * il.UnitPrice) AS TotalRevenue
FROM InvoiceLine il
JOIN Track t ON il.TrackId = t.TrackId
GROUP BY t.TrackId
ORDER BY TotalRevenue DESC
LIMIT 10;
"""

df = pd.read_sql(query5, conn)
print(df)

# --------------------------------------------------
# 4️⃣ Revenue per Country
# Joining Invoice and Customer tables to determine
# which regions generate the highest revenue.
# -------------------------------------------------- 

query2 = """
SELECT 
    c.Country,
    SUM(i.Total) AS TotalRevenue
FROM Invoice i
JOIN Customer c ON i.CustomerId = c.CustomerId
GROUP BY c.Country
ORDER BY TotalRevenue DESC;
"""

df2 = pd.read_sql(query2, conn)
print(df2)

# --------------------------------------------------
# 5️⃣ Monthly Revenue Performance
# Aggregating total revenue per month to analyze
# time-based trends and business stability.
# --------------------------------------------------

query3 = """
SELECT 
    strftime('%Y-%m', InvoiceDate) AS Month,
    SUM(Total) AS MonthlyRevenue
FROM Invoice
GROUP BY Month
ORDER BY Month;
"""

df3 = pd.read_sql(query3, conn)
print(df3)

# --------------------------------------------------
# 6️⃣ Ranking Countries by Revenue (Window Function)
# Using RANK() to assign rankings based on total revenue.
# Demonstrates advanced SQL window function usage.
# --------------------------------------------------

query4 = """
SELECT 
    Country,
    TotalRevenue,
    RANK() OVER (ORDER BY TotalRevenue DESC) AS RevenueRank
FROM (
    SELECT 
        c.Country,
        SUM(i.Total) AS TotalRevenue
    FROM Invoice i
    JOIN Customer c ON i.CustomerId = c.CustomerId
    GROUP BY c.Country
);
"""

df4 = pd.read_sql(query4, conn)
print(df4)

# --------------------------------------------------
# 7️⃣ Detailed Transaction View (Multi-Table JOIN)
# Combining product, customer, invoice, and sales data
# to generate a full transactional overview.
# --------------------------------------------------

query6 = """
SELECT 
    t.Name AS TrackName,
    c.FirstName || ' ' || c.LastName AS CustomerName,
    c.Country,
    il.Quantity,
    il.UnitPrice,
    i.InvoiceDate
FROM InvoiceLine il
JOIN Track t ON il.TrackId = t.TrackId
JOIN Invoice i ON il.InvoiceId = i.InvoiceId
JOIN Customer c ON i.CustomerId = c.CustomerId
LIMIT 10;
"""

df2 = pd.read_sql(query6, conn)
print(df2)

# --------------------------------------------------
# 8️⃣ Top Customers by Revenue
# Identifying the highest-value customers based
# on total spending across invoices.
# --------------------------------------------------

query_top_customer = """
SELECT 
    c.FirstName || ' ' || c.LastName AS CustomerName,
    c.Country,
    SUM(i.Total) AS TotalRevenue
FROM Invoice i
JOIN Customer c ON i.CustomerId = c.CustomerId
GROUP BY c.CustomerId
ORDER BY TotalRevenue DESC
LIMIT 5;
"""

df_top_customer = pd.read_sql(query_top_customer, conn)
print(df_top_customer)

# --------------------------------------------------
# 9️⃣ Monthly Revenue Visualization
# Plotting revenue trend over time using matplotlib.
# --------------------------------------------------

import matplotlib.pyplot as plt

df_monthly = df3

plt.figure(figsize=(12,5))
plt.plot(df_monthly["Month"], df_monthly["MonthlyRevenue"])

plt.xticks(df_monthly["Month"][::3], rotation=45)  
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.title("Monthly Revenue Trend")

plt.tight_layout()
plt.show()

# --------------------------------------------------
# Close Database Connection
# --------------------------------------------------

conn.close()
print("\nDatabase connection closed successfully.")