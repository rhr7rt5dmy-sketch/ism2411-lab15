import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned sales data
df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

# ==========================================
# Q1: Revenue by Region
# Business question: Which region generates the most revenue?
# ==========================================

# Calculate total revenue for each region
region_revenue = df.groupby("region")["revenue"].sum().reset_index()

# Sort from highest to lowest revenue
region_revenue = region_revenue.sort_values("revenue", ascending=False)

# Create the bar chart
plt.figure(figsize=(9, 5))
plt.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")

# Add title and labels
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# Identify the highest-revenue region
top_region = region_revenue.iloc[0]

print(
    f"{top_region['region']} generated "
    f"${top_region['revenue']:,.2f} in revenue, "
    "the highest of all regions."
)



# ==========================================
# Q2: Monthly Revenue Trend
# Business question: Which month generates the most revenue?
# ==========================================

# Extract the month from each order date
df["month"] = df["order_date"].dt.month

# Calculate total revenue for each month
monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()

# Create the line chart
plt.figure(figsize=(9, 5))
plt.plot(
    monthly_revenue["month"],
    monthly_revenue["revenue"],
    marker="o",
    color="green"
)

# Show all 12 months on the x-axis
plt.xticks(range(1, 13))

# Add title and labels
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

# Calculate peak month and percentage above average
peak_month = monthly_revenue.loc[monthly_revenue["revenue"].idxmax()]
average_revenue = monthly_revenue["revenue"].mean()

percentage_above_average = (
    (peak_month["revenue"] - average_revenue) / average_revenue
) * 100

print(
    f"Month {int(peak_month['month'])} had the highest revenue at "
    f"${peak_month['revenue']:,.2f}, "
    f"{percentage_above_average:.2f}% above the monthly average."
)


# ==========================================
# Q3: Order Size Distribution
# Business question: How are order revenues distributed?
# ==========================================

# Create a histogram of order revenue
plt.figure(figsize=(9, 5))
plt.hist(df["revenue"], bins=20, color="orange", edgecolor="black")

# Add title and labels
plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")

plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

# Calculate median and mean order revenue
median_revenue = df["revenue"].median()
mean_revenue = df["revenue"].mean()

print(f"Median order revenue: ${median_revenue:,.2f}")
print(f"Mean order revenue: ${mean_revenue:,.2f}")

# The distribution is right-skewed if the mean is greater than the median.
# This means a small number of large orders pull the average upward.
# The median may better represent a typical order.


# ==========================================
# Q4: Revenue by Product Category
# Business question: Which product categories generate the most revenue?
# A bar chart is appropriate because it compares revenue across categories.
# ==========================================

# Calculate total revenue by product category
category_revenue = df.groupby("product_category")["revenue"].sum().reset_index()

# Sort categories from highest to lowest
category_revenue = category_revenue.sort_values("revenue", ascending=False)

# Create the bar chart
plt.figure(figsize=(10, 6))
plt.bar(category_revenue["product_category"], category_revenue["revenue"],
        color="darkgreen")

plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

print("Top product category:")
print(category_revenue.iloc[0])

# ==========================================
# Q5: Seaborn Version of Revenue by Region
# ==========================================

plt.figure(figsize=(9, 5))

sns.barplot(
    data=region_revenue,
    x="region",
    y="revenue",
    color="steelblue"
)

plt.title("Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# Seaborn creates attractive statistical charts with less formatting code.
# Its default styling differs from Matplotlib.


# ==========================================
# Q6: Multiple Aggregations
# Business question: Which region has the most orders and highest average order value?
# ==========================================

# Calculate total revenue and order count per region
region_stats = df.groupby("region").agg({
    "revenue": "sum",
    "order_id": "count"
}).reset_index()

# Rename columns for clarity
region_stats = region_stats.rename(columns={
    "revenue": "total_revenue",
    "order_id": "order_count"
})

# Calculate average order value
region_stats["average_order_value"] = (
    region_stats["total_revenue"] / region_stats["order_count"]
)

print("\nRevenue and Order Statistics by Region:")
print(region_stats)

# Identify the region with the most orders
most_orders = region_stats.loc[region_stats["order_count"].idxmax()]

# Identify the region with the highest average order value
highest_aov = region_stats.loc[
    region_stats["average_order_value"].idxmax()
]

# The region with the most orders is the highest-volume region.
# The region with the highest average order value generates the most revenue per order.
print(f"\nMost orders: {most_orders['region']}")
print(f"Highest average order value: {highest_aov['region']}")

print(f"Highest average order value: ${highest_aov['average_order_value']:,.2f}")


# ==========================================
# SELF-ASSESSMENT
# ==========================================

# 1. My four charts use appropriate chart types, titles, and labels
# to communicate their findings. The revenue charts compare regions
# and product categories, the line chart shows monthly trends, and
# the histogram displays the distribution of order revenue. Including
# dollar amounts in the findings makes the results easier to understand.

# 2. South generated $605,454.95 in revenue, making it the highest-
# revenue region. December was the peak month with $199,684.11 in
# revenue, which was 26.48% above the monthly average. The mean order
# revenue was $409.32, compared to a median of $144.99. This indicates
# a right-skewed distribution, where a small number of large orders
# increase the average.

# 3. The most difficult part of this lab was setting up the Python
# environment and making sure the data and chart folders were correct.
# I also had to learn how to combine groupby, aggregation, and
# visualization methods. This helped me understand the workflow
# required for the capstone.