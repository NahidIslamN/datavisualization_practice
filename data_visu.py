import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ===============================
# Load and prepare dataset
# ===============================
def load_data(file_path="data.csv"):
    df = pd.read_csv(file_path, encoding="latin1")
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], errors='coerce')
    df['TotalSales'] = df['Quantity'] * df['UnitPrice']
    return df

# ===============================
# 1. Top 10 Products Sold
# ===============================
def top_products_chart(df):
    top_products = df.groupby("Description")["Quantity"].sum().nlargest(10)
    plt.figure(figsize=(10, 6))
    sns.barplot(x=top_products.values, y=top_products.index, palette="viridis")
    plt.title("Top 10 Products Sold", fontsize=16)
    plt.xlabel("Quantity Sold")
    plt.ylabel("Product")
    plt.show()

# ===============================
# 2. Sales by Country
# ===============================
def sales_by_country_chart(df):
    top_countries = df.groupby("Country")["TotalSales"].sum().nlargest(10)
    plt.figure(figsize=(10, 6))
    sns.barplot(x=top_countries.values, y=top_countries.index, palette="magma")
    plt.title("Top 10 Countries by Sales", fontsize=16)
    plt.xlabel("Total Sales")
    plt.ylabel("Country")
    plt.show()

# ===============================
# 3. Monthly Sales Trend
# ===============================
def monthly_sales_chart(df):
    monthly_sales = df.set_index("InvoiceDate").resample("M")["TotalSales"].sum()
    plt.figure(figsize=(12, 6))
    plt.plot(monthly_sales.index, monthly_sales.values, marker="o", color="teal")
    plt.title("Monthly Sales Trend", fontsize=16)
    plt.xlabel("Month")
    plt.ylabel("Total Sales")
    plt.grid(True)
    plt.show()

# ===============================
# 4. Customer Purchase Distribution
# ===============================
# ===============================
# 4. Sales by Hour of Day
# ===============================
def sales_by_hour_chart(df):
    df["Hour"] = df["InvoiceDate"].dt.hour
    hourly_sales = df.groupby("Hour")["TotalSales"].sum()

    plt.figure(figsize=(10, 6))
    sns.lineplot(x=hourly_sales.index, y=hourly_sales.values, marker="o", color="purple")
    plt.title("Sales by Hour of Day", fontsize=16)
    plt.xlabel("Hour of Day (0–23)")
    plt.ylabel("Total Sales")
    plt.grid(True)
    plt.show()


# ===============================
# 5. Sales Breakdown (Quantity × Price)
# ===============================
def sales_breakdown_chart(df):
    sample_df = df.sample(1000, random_state=42) if len(df) > 1000 else df
    plt.figure(figsize=(10, 6))
    sns.scatterplot(
        data=sample_df,
        x="Quantity", y="UnitPrice",
        size="TotalSales", hue="TotalSales",
        palette="coolwarm", alpha=0.6
    )
    plt.xlim(0, 100)
    plt.title("Sales Breakdown (Quantity vs Price)", fontsize=16)
    plt.xlabel("Quantity")
    plt.ylabel("Unit Price")
    plt.show()

# ===============================
# Run All Dashboards
# ===============================
if __name__ == "__main__":
    df = load_data("data.csv")
    top_products_chart(df)
    sales_by_country_chart(df)
    monthly_sales_chart(df)
    sales_by_hour_chart(df)
    sales_breakdown_chart(df)
