import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def run_analysis():
    print("Starting Data Analysis Pipeline...")
    
    # 1. Load Data
    input_file = "sales_data.csv"
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found. Run generate_data.py first.")
        return
        
    df = pd.read_csv(input_file)
    print(f"Loaded raw dataset of shape: {df.shape}")
    
    # 2. Data Cleaning
    print("\n--- Cleaning Data ---")
    
    # Remove duplicates
    initial_len = len(df)
    df.drop_duplicates(inplace=True)
    duplicates_removed = initial_len - len(df)
    print(f"Removed {duplicates_removed} duplicate rows.")
    
    # Check for missing values
    print("Missing values before cleaning:")
    print(df.isnull().sum()[df.isnull().sum() > 0])
    
    # Impute missing CustomerAge with median
    median_age = df['CustomerAge'].median()
    df['CustomerAge'] = df['CustomerAge'].fillna(median_age)
    
    # Impute missing Rating with mean rating (rounded)
    mean_rating = round(df['Rating'].mean(), 1)
    df['Rating'] = df['Rating'].fillna(mean_rating)
    
    print("Missing values after cleaning:")
    print(df.isnull().sum())
    
    # Create Calculated Columns
    df['Revenue'] = df['Price'] * df['Quantity']
    df['Date'] = pd.to_datetime(df['Date'])
    df['YearMonth'] = df['Date'].dt.to_period('M')
    
    # 3. Compute Business KPIs
    print("\n--- Computing KPIs ---")
    total_revenue = df['Revenue'].sum()
    total_orders = df['OrderID'].nunique()
    aov = total_revenue / total_orders
    avg_rating = df['Rating'].mean()
    
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print(f"Total Orders: {total_orders}")
    print(f"Average Order Value (AOV): ${aov:.2f}")
    print(f"Average Customer Satisfaction Rating: {avg_rating:.2f} / 5.0")
    
    # 4. Generate Visualizations
    print("\n--- Generating Visualizations ---")
    os.makedirs("plots", exist_ok=True)
    sns.set_theme(style="whitegrid")
    
    # Plot 1: Monthly Sales Trend
    plt.figure(figsize=(10, 5))
    monthly_sales = df.groupby('YearMonth')['Revenue'].sum().reset_index()
    monthly_sales['YearMonth'] = monthly_sales['YearMonth'].astype(str)
    sns.lineplot(data=monthly_sales, x='YearMonth', y='Revenue', marker='o', color='#1f77b4', linewidth=2.5)
    plt.title("Monthly Revenue Performance (Past 12 Months)", fontsize=14, fontweight='bold', pad=15)
    plt.xlabel("Month", fontsize=12)
    plt.ylabel("Revenue ($)", fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("plots/monthly_sales_trend.png", dpi=150)
    plt.close()
    
    # Plot 2: Revenue by Product Category
    plt.figure(figsize=(8, 5))
    category_sales = df.groupby('Category')['Revenue'].sum().sort_values(ascending=False).reset_index()
    sns.barplot(data=category_sales, x='Category', y='Revenue', hue='Category', legend=False, palette='viridis')
    plt.title("Revenue Contribution by Product Category", fontsize=14, fontweight='bold', pad=15)
    plt.xlabel("Product Category", fontsize=12)
    plt.ylabel("Total Revenue ($)", fontsize=12)
    plt.tight_layout()
    plt.savefig("plots/category_sales.png", dpi=150)
    plt.close()
    
    # Plot 3: Customer Age Distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x='CustomerAge', bins=15, kde=True, color='#2ca02c')
    plt.title("Customer Demographic Profile (Age Distribution)", fontsize=14, fontweight='bold', pad=15)
    plt.xlabel("Age", fontsize=12)
    plt.ylabel("Number of Customers", fontsize=12)
    plt.tight_layout()
    plt.savefig("plots/customer_age_distribution.png", dpi=150)
    plt.close()
    
    print("Visualizations saved to plots/ folder.")
    
    # 5. Generate Markdown Report
    print("\n--- Writing Insights Report ---")
    
    # Find top product
    top_product = df.groupby('Product')['Revenue'].sum().idxmax()
    top_product_rev = df.groupby('Product')['Revenue'].sum().max()
    
    # Find top payment method
    top_payment = df['PaymentMethod'].value_counts().idxmax()
    top_payment_pct = (df['PaymentMethod'].value_counts().max() / len(df)) * 100
    
    report_content = f"""# E-Commerce Sales Performance & Insights Report

This data analysis report summarizes the performance of the e-commerce sales catalog, outlining core business indicators, data cleaning steps, and user demographics.

## 📊 Core Business KPIs

* **Total Revenue:** ${total_revenue:,.2f}
* **Total Transactions:** {total_orders:,}
* **Average Order Value (AOV):** ${aov:.2f}
* **Average Product Rating:** {avg_rating:.2f} / 5.0

---

## 🧹 Data Quality & Cleaning Summary

* **Duplicate Records:** Removed **{duplicates_removed}** exact duplicate entries.
* **Missing Age Demographics:** Imputed missing values utilizing the median age (**{median_age:.0f}**).
* **Missing Feedback Ratings:** Imputed missing feedback scores utilizing the mean product rating (**{mean_rating:.1f}**).

---

## 🔍 Key Analytical Insights

1. **Top Product Performer:** The **{top_product}** is the highest revenue generator, contributing **${top_product_rev:,.2f}** to total sales.
2. **Category Leader:** **Electronics** represents the largest market segment, outperforming Home, Fashion, and Sports categories.
3. **Transaction Preferences:** Customers prefer checking out with **{top_payment}**, which handles **{top_payment_pct:.1f}%** of all transactions.
4. **Customer Demographics:** The core customer demographic peaks around **{df['CustomerAge'].mean():.0f} years old**, indicating a young-adult and mid-career target audience.

---

## 📈 Visualizations (Stored in `plots/` folder)

* **Monthly Trend:** `plots/monthly_sales_trend.png` (Reveals sales volume shifts over the last 12 months)
* **Category Revenue:** `plots/category_sales.png` (Details which departments represent the highest values)
* **Age Histograms:** `plots/customer_age_distribution.png` (Charts the age density of the buying base)
"""
    
    with open("sales_insights_report.md", "w", encoding="utf-8") as f:
        f.write(report_content)
        
    print("Successfully generated report: sales_insights_report.md")

if __name__ == "__main__":
    run_analysis()
