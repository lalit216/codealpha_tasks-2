
# Retail Sales Exploratory Data Analysis (EDA)

# 1. Project Overview

This project performs Exploratory Data Analysis (EDA)
on a retail sales dataset using Python.

The main purpose is to understand sales performance,
identify trends, find unusual values and discover
useful business insights.

# 2. Project Objectives

1. Ask meaningful questions about the dataset.
2. Explore dataset structure and data types.
3. Identify sales trends and patterns.
4. Detect unusual values and data problems.
5. Test business assumptions using statistics.
6. Create charts to understand sales performance.

# 3. Technologies Used

- Python
- Pandas
- Matplotlib
- SciPy
- VS Code

# 4. Project Folder Structure

Retail Sales EDA/
|
|-- data/
|   |-- clean_sales.csv
|
|-- output/
|   |-- monthly_sales_trend.png
|   |-- sales_by_category.png
|   |-- sales_by_region.png
|   |-- profit_distribution.png
|   |-- sales_vs_profit.png
|   |-- sales_by_category.csv
|   |-- sales_by_region.csv
|   |-- monthly_sales.csv
|
|-- main.py
|-- README.md
|-- requirements.txt

# 5. Dataset Description

The project uses a cleaned retail sales dataset.

The dataset contains information such as:

- Order ID
- Order Date
- Product Category
- Region
- Customer Segment
- Sales
- Profit
- Quantity
- Discount

# 6. Analysis Performed

# A. Dataset Exploration
- Display first five records.
- Check total rows and columns.
- Check column names and data types.
- Calculate statistical summaries.

# B. Sales Analysis
- Category-wise sales.
- Region-wise sales.
- Customer segment sales.
- Monthly sales trends.

# C. Data Quality Checks
- Missing values.
- Duplicate records.
- Negative profit.
- Invalid quantity.
- Incorrect discount values.
- Unusual sales and profit values using IQR.

# D. Hypothesis Testing

Test 1:
Check whether average order profit is different
from zero using a one-sample t-test.

Test 2:
Check whether average order sales differ across
product categories using one-way ANOVA.

# E. Data Visualization
Create charts using Matplotlib.

1. Monthly Sales Trend
2. Total Sales by Product Category
3. Total Sales by Region
4. Profit Distribution
5. Sales vs Profit

# 7. Installation and Setup

Step 1: Install Python.

Step 2: Install required libraries.

Open the VS Code terminal and run:

pip install -r requirements.txt

Step 3: Check project folders and dataset location.

Step 4: Run the Python program.

python main.py

# 8. Project Outputs

After running the program:

- Sales analysis results are displayed.
- Statistical test results are displayed.
- Data quality issues are identified.
- Five charts are generated.
- Three CSV summary files are generated.

All output files are saved in the output folder.

# 9. Business Benefits

- Understand monthly sales performance.
- Identify the best-performing categories.
- Compare regional sales.
- Understand profit and loss.
- Identify unusual sales records.
- Support better business decisions.

# 10. Conclusion

This project uses Python, Pandas, Matplotlib
and SciPy to perform Exploratory Data Analysis
on retail sales data.
The analysis helps identify business trends,
understand sales performance, detect data
problems and generate useful insights.
