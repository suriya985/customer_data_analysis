import pandas as pd

# Load customer data
df = pd.read_csv("customer_data.csv")

# Show first 5 rows
print(df.head())

# Show dataset information
print(df.info())
print("\nGender-wise Shopping Analysis")

print(df.groupby("gender")["quantity"].sum())
print("\nRevenue by Gender")

df["revenue"] = df["quantity"] * df["price"]

print(df.groupby("gender")["revenue"].sum())
print("\nShopping Analysis by Age Group")

df["age_group"] = pd.cut(
    df["age"],
    bins=[0, 19, 29, 39, 49, 59, 100],
    labels=["Under 20", "20-29", "30-39",
            "40-49", "50-59", "60+"]
)

print(df.groupby("age_group", observed=False)["quantity"].sum())
print("\nProduct Category Analysis")

category_analysis = df.groupby("category").agg(
    total_products=("quantity", "sum"),
    total_revenue=("revenue", "sum")
)

print(category_analysis.sort_values(
    by="total_products", ascending=False
))
print("\nPayment Method Analysis")

payment_analysis = df.groupby("payment_method").agg(
    total_transactions=("invoice_no", "count"),
    total_products=("quantity", "sum"),
    total_revenue=("revenue", "sum")
)

print(payment_analysis)
import matplotlib.pyplot as plt

category_revenue = df.groupby("category")["revenue"].sum()

plt.figure(figsize=(10, 6))
category_revenue.plot(kind="bar")

plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/revenue_by_category.png")
plt.show()
gender_revenue = df.groupby("gender")["revenue"].sum()

plt.figure(figsize=(7, 5))
gender_revenue.plot(kind="bar")

plt.title("Revenue by Gender")
plt.xlabel("Gender")
plt.ylabel("Total Revenue")

plt.tight_layout()
plt.savefig("charts/revenue_by_gender.png")
plt.show()
age_revenue = df.groupby("age_group", observed=False)["revenue"].sum()

plt.figure(figsize=(9, 5))
age_revenue.plot(kind="bar")

plt.title("Revenue by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Total Revenue")

plt.tight_layout()
plt.savefig("charts/revenue_by_age_group.png")
plt.show()
payment_count = df["payment_method"].value_counts()

plt.figure(figsize=(7, 7))
payment_count.plot(kind="pie", autopct="%1.1f%%")

plt.title("Payment Method Distribution")
plt.ylabel("")

plt.tight_layout()
plt.savefig("charts/payment_method_distribution.png")
plt.show()
mall_revenue = df.groupby("shopping_mall")["revenue"].sum()

plt.figure(figsize=(12, 6))
mall_revenue.sort_values(ascending=False).plot(kind="bar")

plt.title("Revenue by Shopping Mall")
plt.xlabel("Shopping Mall")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/revenue_by_shopping_mall.png")
plt.show()
category_quantity = df.groupby("category")["quantity"].sum()

plt.figure(figsize=(10, 6))
category_quantity.plot(kind="bar")

plt.title("Products Sold by Category")
plt.xlabel("Product Category")
plt.ylabel("Total Quantity Sold")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/productss_sold_by_category.png")
plt.show()
payment_revenue = df.groupby("payment_method")["revenue"].sum()

plt.figure(figsize=(8, 5))
payment_revenue.plot(kind="bar")

plt.title("Revenue by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Total Revenue")

plt.tight_layout()
plt.savefig("charts/revenue_by_payment_method.png")
plt.show()
payment_gender = df.groupby(
    ["gender", "payment_method"]
)["invoice_no"].count().unstack()

payment_gender.plot(kind="bar", figsize=(9, 6))

plt.title("Payment Methods by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Transactions")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/payment_methods_by_gender.png")
plt.show()
print("\nOVERALL BUSINESS SUMMARY")

print("Total Transactions:", len(df))
print("Total Products Sold:", df["quantity"].sum())
print("Total Revenue:", df["revenue"].sum())
print("Average Revenue per Transaction:", df["revenue"].mean())
print("Unique Customers:", df["customer_id"].nunique())
df.to_csv("customer_analysis_results.csv", index=False)

print("Analysis results saved successfully!")
age_quantity = df.groupby("age_group", observed=False)["quantity"].sum()

plt.figure(figsize=(9, 5))
age_quantity.plot(kind="bar")

plt.title("Products Sold by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Total Products Sold")

plt.tight_layout()
plt.savefig("charts/products_sold_by_age_group.png")
plt.show()