import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def create_raw_sales_dataset():
    """
    Generates a mock e-commerce sales dataset with built-in anomalies 
    (missing values, duplicates) to demonstrate data cleaning.
    """
    np.random.seed(42)
    num_rows = 1200
    
    # Generate dates over the last year
    start_date = datetime(2025, 1, 1)
    dates = [start_date + timedelta(days=int(np.random.randint(0, 365))) for _ in range(num_rows)]
    
    # Products and categories
    products = {
        "Laptop": ("Electronics", 899.99),
        "Smartphone": ("Electronics", 599.99),
        "Wireless Headphones": ("Electronics", 99.99),
        "Running Shoes": ("Sports", 79.99),
        "Yoga Mat": ("Sports", 29.99),
        "Coffee Maker": ("Home", 49.99),
        "Desk Lamp": ("Home", 19.99),
        "Leather Jacket": ("Fashion", 149.99),
        "T-Shirt": ("Fashion", 19.99)
    }
    
    prod_names = list(products.keys())
    selected_prods = np.random.choice(prod_names, size=num_rows)
    
    categories = [products[p][0] for p in selected_prods]
    prices = [products[p][1] for p in selected_prods]
    
    # Quantities (mostly 1, 2, or 3)
    quantities = np.random.choice([1, 2, 3, 4], size=num_rows, p=[0.7, 0.2, 0.08, 0.02])
    
    # Customer details
    customer_ages = np.random.normal(loc=34, scale=12, size=num_rows).astype(int)
    # Clip ages to realistic range
    customer_ages = np.clip(customer_ages, 18, 75)
    
    segments = np.random.choice(["New", "Returning"], size=num_rows, p=[0.4, 0.6])
    payments = np.random.choice(["Credit Card", "PayPal", "Apple Pay", "Google Pay"], size=num_rows)
    ratings = np.random.choice([1, 2, 3, 4, 5], size=num_rows, p=[0.05, 0.05, 0.15, 0.35, 0.40])
    
    # Combine into a DataFrame
    df = pd.DataFrame({
        "OrderID": [10000 + i for i in range(num_rows)],
        "Date": [d.strftime("%Y-%m-%d") for d in dates],
        "Product": selected_prods,
        "Category": categories,
        "Price": prices,
        "Quantity": quantities,
        "CustomerAge": customer_ages,
        "Segment": segments,
        "PaymentMethod": payments,
        "Rating": ratings
    })
    
    # Inject anomalies for cleaning demonstration
    # 1. Missing CustomerAge (nulls)
    df.loc[df.sample(frac=0.03).index, 'CustomerAge'] = np.nan
    
    # 2. Missing Ratings (nulls)
    df.loc[df.sample(frac=0.05).index, 'Rating'] = np.nan
    
    # 3. Duplicate rows (exact copies)
    duplicates = df.sample(n=25)
    df = pd.concat([df, duplicates], ignore_index=True)
    
    # Shuffle the dataset
    df = df.sample(frac=1).reset_index(drop=True)
    
    # Save file
    output_path = "sales_data.csv"
    df.to_csv(output_path, index=False)
    print(f"Generated raw sales dataset with {len(df)} rows.")
    print(f"Saved raw data to: {output_path}")

if __name__ == "__main__":
    create_raw_sales_dataset()
