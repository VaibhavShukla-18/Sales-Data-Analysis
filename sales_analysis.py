"""
Week 3 Project: Sales Data Analysis

Author: Vaibhav Shukla
Description:
Analyze sales data using Pandas to calculate key metrics,
clean the dataset, and generate a sales report.
"""

import pandas as pd


def load_data(file_path):
    """
    Load the CSV dataset.
    """
    try:
        df = pd.read_csv(file_path)
        print("Dataset loaded successfully!\n")
        return df
    except FileNotFoundError:
        print("Error: CSV file not found.")
        return None

def check_missing_values(df):
    """
    Display missing values in each column.
    """
    print("\n" + "=" * 60)
    print("MISSING VALUES")
    print("=" * 60)
    print(df.isnull().sum())


def remove_duplicates(df):
    """
    Remove duplicate rows from the dataset.
    """
    duplicate_count = df.duplicated().sum()

    print("\n" + "=" * 60)
    print("DUPLICATE RECORDS")
    print("=" * 60)
    print(f"Duplicate Rows: {duplicate_count}")

    df = df.drop_duplicates()

    print(f"Rows after removing duplicates: {len(df)}")

    return df

def analyze_sales(df):
    """
    Calculate and display sales metrics.
    """

    print("\n" + "=" * 60)
    print("SALES ANALYSIS")
    print("=" * 60)

    total_revenue = df["Total_Sales"].sum()
    average_sale = df["Total_Sales"].mean()
    highest_sale = df["Total_Sales"].max()
    lowest_sale = df["Total_Sales"].min()
    total_quantity = df["Quantity"].sum()

    best_product = (
        df.groupby("Product")["Total_Sales"]
        .sum()
        .idxmax()
    )

    print(f"Total Revenue       : ₹{total_revenue:,.2f}")
    print(f"Average Sale        : ₹{average_sale:,.2f}")
    print(f"Highest Sale        : ₹{highest_sale:,.2f}")
    print(f"Lowest Sale         : ₹{lowest_sale:,.2f}")
    print(f"Total Quantity      : {total_quantity}")
    print(f"Best Selling Product: {best_product}")
def dataset_summary(df):
    """
    Display dataset information.
    """

    print("\n" + "=" * 60)
    print("DATASET SUMMARY")
    print("=" * 60)

    print(f"Rows            : {df.shape[0]}")
    print(f"Columns         : {df.shape[1]}")
    print(f"Missing Values  : {df.isnull().sum().sum()}")
    print(f"Duplicate Rows  : {df.duplicated().sum()}")
def main():
    file_path = "sales_data.csv"
    df = load_data(file_path)

    if df is None:
        return

    print("=" * 60)
    print("FIRST 5 ROWS")
    print("=" * 60)
    print(df.head())

    print("\n" + "=" * 60)
    print("LAST 5 ROWS")
    print("=" * 60)
    print(df.tail())

    print("\n" + "=" * 60)
    print("DATASET SHAPE")
    print("=" * 60)
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\n" + "=" * 60)
    print("COLUMN NAMES")
    print("=" * 60)
    print(df.columns.tolist())

    print("\n" + "=" * 60)
    print("DATA TYPES")
    print("=" * 60)
    print(df.dtypes)

    check_missing_values(df)

    df = remove_duplicates(df)

    dataset_summary(df)

    analyze_sales(df)

if __name__ == "__main__":
    main()