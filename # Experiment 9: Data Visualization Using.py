# Experiment 9: Data Visualization Using Matplotlib
# Retail sales analysis and visualizations using Pandas and Matplotlib.

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


DATA_FILE = Path(__file__).with_name("#Experiment 9 Retail Sales Dataset.csv")
REQUIRED_COLUMNS = {"Date", "Units_Sold", "Unit_Price", "Category", "Region"}


def main():
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_FILE.name}. Place the retail sales CSV "
            "in the same folder as this Python file."
        )

    df = pd.read_csv(DATA_FILE)
    missing_columns = REQUIRED_COLUMNS - set(df.columns)
    if missing_columns:
        raise ValueError(
            "The dataset is missing required columns: "
            + ", ".join(sorted(missing_columns))
        )

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Units_Sold"] = pd.to_numeric(df["Units_Sold"], errors="coerce")
    df["Unit_Price"] = pd.to_numeric(df["Unit_Price"], errors="coerce")
    df = df.dropna(subset=["Date", "Units_Sold", "Unit_Price", "Category", "Region"])
    if df.empty:
        raise ValueError("The dataset has no valid sales records to analyze.")

    df["Revenue"] = df["Units_Sold"] * df["Unit_Price"]

    print("----- RETAIL SALES DATASET -----")
    print(df.head())
    print("\nTotal Units Sold:", df["Units_Sold"].sum())
    print("Total Revenue: Rs.", round(df["Revenue"].sum(), 2))

    monthly_sales = df.groupby(df["Date"].dt.to_period("M"))["Revenue"].sum()
    category_sales = df.groupby("Category")["Revenue"].sum()
    region_sales = df.groupby("Region")["Revenue"].sum()

    print("\n----- MONTHLY REVENUE -----")
    print(monthly_sales)
    print("\n----- CATEGORY-WISE REVENUE -----")
    print(category_sales)
    print("\n----- REGION-WISE REVENUE -----")
    print(region_sales)

    # Line chart: monthly revenue
    plt.figure(figsize=(9, 5))
    plt.plot(monthly_sales.index.astype(str), monthly_sales.values,
             marker="o", linewidth=2, label="Monthly Revenue")
    plt.title("Monthly Retail Revenue")
    plt.xlabel("Month")
    plt.ylabel("Revenue (Rs.)")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()

    # Bar chart: category-wise revenue
    plt.figure(figsize=(8, 5))
    category_sales.plot(kind="bar", color="lightgreen", edgecolor="black")
    plt.title("Category-wise Revenue Comparison")
    plt.xlabel("Product Category")
    plt.ylabel("Revenue (Rs.)")
    plt.xticks(rotation=0)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()

    # Pie chart: region-wise revenue
    plt.figure(figsize=(7, 7))
    plt.pie(region_sales, labels=region_sales.index, autopct="%1.1f%%", startangle=90)
    plt.title("Region-wise Revenue Distribution")
    plt.tight_layout()

    # Scatter plot: units sold versus revenue
    plt.figure(figsize=(8, 5))
    plt.scatter(df["Units_Sold"], df["Revenue"], color="red", marker="o")
    plt.title("Units Sold vs Revenue")
    plt.xlabel("Units Sold")
    plt.ylabel("Revenue (Rs.)")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()

    print("\nData Visualization Completed Successfully!")
    plt.show()


if __name__ == "__main__":
    main()
