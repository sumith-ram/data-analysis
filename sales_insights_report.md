# E-Commerce Sales Performance & Insights Report

This data analysis report summarizes the performance of the e-commerce sales catalog, outlining core business indicators, data cleaning steps, and user demographics.

## 📊 Core Business KPIs

* **Total Revenue:** $370,602.99
* **Total Transactions:** 1,200
* **Average Order Value (AOV):** $308.84
* **Average Product Rating:** 3.97 / 5.0

---

## 🧹 Data Quality & Cleaning Summary

* **Duplicate Records:** Removed **25** exact duplicate entries.
* **Missing Age Demographics:** Imputed missing values utilizing the median age (**34**).
* **Missing Feedback Ratings:** Imputed missing feedback scores utilizing the mean product rating (**4.0**).

---

## 🔍 Key Analytical Insights

1. **Top Product Performer:** The **Laptop** is the highest revenue generator, contributing **$161,098.21** to total sales.
2. **Category Leader:** **Electronics** represents the largest market segment, outperforming Home, Fashion, and Sports categories.
3. **Transaction Preferences:** Customers prefer checking out with **PayPal**, which handles **26.2%** of all transactions.
4. **Customer Demographics:** The core customer demographic peaks around **34 years old**, indicating a young-adult and mid-career target audience.

---

## 📈 Visualizations (Stored in `plots/` folder)

* **Monthly Trend:** `plots/monthly_sales_trend.png` (Reveals sales volume shifts over the last 12 months)
* **Category Revenue:** `plots/category_sales.png` (Details which departments represent the highest values)
* **Age Histograms:** `plots/customer_age_distribution.png` (Charts the age density of the buying base)
