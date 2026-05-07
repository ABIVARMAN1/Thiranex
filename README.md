# Cafe Sales Data Cleaning & Visualization ☕📊

## Overview
This project demonstrates end-to-end data preprocessing and exploratory data analysis (EDA) using Python. It transforms a intentionally messy "dirty" dataset of cafe transactions into a clean, analysis-ready format, culminating in visual business insights.

## Dataset
*   **Source:** `dirty_cafe_sales.csv` (10,000 rows)
*   **Challenges Addressed:** Hidden string errors in numeric columns, missing values, inconsistent text capitalization, whitespace issues, and duplicate records.

## Tech Stack
*   **Language:** Python
*   **Libraries:** `pandas`, `numpy` (Data Cleaning & Manipulation)
*   **Libraries:** `matplotlib`, `seaborn` (Data Visualization)

## Key Features & Methodology
1.  **Data Type Correction:** Forced erroneous text strings within numeric columns (`Quantity`, `Price`, `Total Spent`) into calculable null values.
2.  **Logical Imputation:** Reconstructed missing financial data using the mathematical relationship: `Total Spent = Quantity * Price Per Unit`.
3.  **Categorical Standardization:** Stripped whitespace and applied Title Case to menu items and locations to prevent fragmented grouping.
4.  **Feature Engineering:** Extracted `Month` and `Day of Week` from standardized datetime objects for time-series analysis.
5.  **Data Storytelling:** Generated a comprehensive visual report identifying top-selling items, peak transaction days, revenue distribution, and pricing outliers.

## Visual Insights Generated
*   **Bar Chart:** Total Revenue by Menu Item
*   **Count Plot:** Transaction Volume by Day of the Week
*   **Box Plot:** Distribution of Total Spent per Transaction (Outlier Detection)
*   **Pie Chart:** Revenue Share by Cafe Location

## How to Run the Project
1. Clone this repository to your local machine.
2. Ensure you have the required libraries installed:
   ```bash
   pip install pandas numpy matplotlib seaborn
