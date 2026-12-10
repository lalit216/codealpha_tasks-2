
import pandas as pd # type: ignore
import matplotlib.pyplot as plt # type: ignore
from scipy import stats # type: ignore
from pathlib import Path

PROJECT_FOLDER = Path("Retail Sales EDA").resolve().parent
DATA_FILE = PROJECT_FOLDER / "data" / "clean_sales.csv"
OUTPUT_FOLDER = PROJECT_FOLDER / "output"
OUTPUT_FOLDER.mkdir(exist_ok=True)

df = pd.read_csv(DATA_FILE)

print("\n1. QUESTIONS FOR THIS DATASET")
questions = [
    "Which product category has the highest total sales?",
    "Which region contributes the most sales?",
    "How do sales change over time?",
    "Are some orders making a loss?",
    "Do average order sales differ across product categories?",
    "Are there missing values, duplicates, or unusual values?"
]
for number, question in enumerate(questions, start=1):
    print(f"{number}. {question}")


print("\n2. DATA STRUCTURE")
print("Dataset shape (rows, columns):", df.shape)
print("\nFirst five rows:")
print(df.head())
print("\nColumn names and data types:")
print(df.dtypes)
print("\nDataset information:")
df.info()

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

print("\n3. SUMMARY STATISTICS")
numeric_columns = df.select_dtypes(include="number").columns
print(df[numeric_columns].describe().round(2))

print("\nTotal sales by category:")
category_sales = df.groupby("category")["sales"].sum().sort_values(ascending=False)
print(category_sales.round(2))

print("\nTotal sales by region:")
region_sales = df.groupby("region")["sales"].sum().sort_values(ascending=False)
print(region_sales.round(2))

print("\nTotal sales by customer segment:")
segment_sales = df.groupby("segment")["sales"].sum().sort_values(ascending=False)
print(segment_sales.round(2))

print("\nMonthly sales:")
monthly_sales = (
    df.dropna(subset=["order_date"])
      .set_index("order_date")["sales"]
      .resample("MS").sum()
)
print(monthly_sales.round(2))


print("\n4. DATA QUALITY CHECKS")
print("Missing values by column:")
print(df.isna().sum())
print("\nExact duplicate rows:", df.duplicated().sum())

if "order_id" in df.columns:
    print("Duplicate order IDs:", df["order_id"].duplicated().sum())

if "region" in df.columns:
    print("Rows with region 'Unknown':", (df["region"].astype(str).str.strip().str.lower() == "unknown").sum())

if "profit" in df.columns:
    loss_orders = df[df["profit"] < 0]
    print("Orders with negative profit:", len(loss_orders))
    print("Total loss from negative-profit orders:", round(loss_orders["profit"].sum(), 2))

if "quantity" in df.columns:
    print("Orders with zero or negative quantity:", (df["quantity"] <= 0).sum())

if "discount" in df.columns:
    print("Discounts outside 0 to 1:", (~df["discount"].between(0, 1)).sum())

def count_iqr_outliers(series):
    clean = series.dropna()
    q1 = clean.quantile(0.25)
    q3 = clean.quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    return int(((clean < lower) | (clean > upper)).sum()), lower, upper

for column in ["sales", "profit"]:
    if column in df.columns:
        count, lower, upper = count_iqr_outliers(df[column])
        print(f"IQR flags for {column}: {count} (outside {lower:.2f} to {upper:.2f})")


print("\n5. HYPOTHESIS TESTS")
print("Test A: Is the average order profit different from zero?")
profits = df["profit"].dropna()
t_stat, p_value = stats.ttest_1samp(profits, popmean=0)
print(f"One-sample t-test: t={t_stat:.3f}, p-value={p_value:.6f}")
if p_value < 0.05:
    print("Result: The average order profit is statistically different from zero (5% level).")
else:
    print("Result: There is not enough evidence that average order profit differs from zero.")

print("\nTest B: Do average order sales differ across product categories?")
category_groups = [
    group["sales"].dropna().values
    for _, group in df.groupby("category")
    if len(group["sales"].dropna()) > 1
]
if len(category_groups) >= 2:
    f_stat, anova_p = stats.f_oneway(*category_groups)
    print(f"One-way ANOVA: F={f_stat:.3f}, p-value={anova_p:.6f}")
    if anova_p < 0.05:
        print("Result: At least one category has a different average order sales value.")
    else:
        print("Result: No statistically significant difference was detected between category means.")
else:
    print("Not enough category groups to run ANOVA.")

print("Note: A small p-value does not explain why a difference exists or prove cause and effect.")

print("\n6. CREATING CHARTS")

# Chart 1: Monthly sales trend
plt.figure(figsize=(10, 5))
monthly_sales.plot(marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_FOLDER / "monthly_sales_trend.png")
plt.close()

# Chart 2: Sales by product category
plt.figure(figsize=(8, 5))
category_sales.sort_values().plot(kind="barh")
plt.title("Total Sales by Product Category")
plt.xlabel("Total Sales")
plt.ylabel("Category")
plt.tight_layout()
plt.savefig(OUTPUT_FOLDER / "sales_by_category.png")
plt.close()

# Chart 3: Sales by region
plt.figure(figsize=(8, 5))
region_sales.sort_values().plot(kind="barh")
plt.title("Total Sales by Region")
plt.xlabel("Total Sales")
plt.ylabel("Region")
plt.tight_layout()
plt.savefig(OUTPUT_FOLDER / "sales_by_region.png")
plt.close()

# Chart 4: Profit distribution
plt.figure(figsize=(8, 5))
df["profit"].dropna().plot(kind="hist", bins=30, edgecolor="black")
plt.title("Distribution of Order Profit")
plt.xlabel("Profit")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig(OUTPUT_FOLDER / "profit_distribution.png")
plt.close()

# Chart 5: Sales and profit relationship
plt.figure(figsize=(8, 5))
plt.scatter(df["sales"], df["profit"], alpha=0.5)
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig(OUTPUT_FOLDER / "sales_vs_profit.png")
plt.close()

category_sales.rename("total_sales").to_csv(OUTPUT_FOLDER / "sales_by_category.csv")
region_sales.rename("total_sales").to_csv(OUTPUT_FOLDER / "sales_by_region.csv")
monthly_sales.rename("total_sales").to_csv(OUTPUT_FOLDER / "monthly_sales.csv")

print(f"Done! Charts and summary files are saved in: {OUTPUT_FOLDER}")
