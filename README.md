# E-Commerce Sales Data Analysis & BI Insights

This project demonstrates a complete data analytics pipeline. It generates raw transactional data containing noise, cleans it (handling duplicates and nulls), computes core business KPIs, outputs visual charts, and saves an analytical insights report.

## 🚀 Key Features

* **Data Simulation:** Realistic transactional generator script (`generate_data.py`).
* **Robust Preprocessing:** Deduplication and median/mean imputation for missing demographics/ratings.
* **Metric Computation:** Automatic calculations of Revenue, Transaction count, and Average Order Value (AOV).
* **Data Visualization:** Generates charts for revenue trends, category breakdown, and customer age distributions.
* **Auto-generated Report:** Spits out a structured markdown report summarizing findings.

## 🛠️ Technology Stack

* **Language:** Python 3
* **Libraries:** `pandas` (data structures), `numpy` (math/arrays), `matplotlib` & `seaborn` (data visualizations)

## 📋 How to Run

1. Make sure Python 3 is installed.
2. Install the dependencies:
   ```bash
   pip install pandas numpy matplotlib seaborn
   ```
3. Generate the raw sales dataset:
   ```bash
   python generate_data.py
   ```
4. Run the data analysis pipeline:
   ```bash
   python analyze.py
   ```

## 📂 Output Artifacts

* `sales_data.csv` — Raw dataset containing generated sales transactions.
* `sales_insights_report.md` — Auto-generated markdown report summarizing findings and business insights.
* `plots/` — Directory containing:
  * `monthly_sales_trend.png` (Monthly revenue curves)
  * `category_sales.png` (Sales split by product groups)
  * `customer_age_distribution.png` (Demographic histograms)
