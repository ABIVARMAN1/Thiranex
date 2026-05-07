import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set a professional visual theme for all charts
sns.set_theme(style="whitegrid")

# ==========================================
# PHASE 1: DATA LOADING & INSPECTION
# ==========================================
print("--- Loading Dataset ---")
# Ensure 'dirty_cafe_sales.csv' is in the same directory as this script
df = pd.read_csv("dirty_cafe_sales.csv")

print(f"Initial Shape: {df.shape}")
print("\nInitial Data Types and Non-Null Counts:")
print(df.info())

# ==========================================
# PHASE 2: DATA CLEANING
# ==========================================
print("\n--- Starting Data Cleaning ---")

# 1. Fix Numeric Columns (Force text errors like 'ERROR' to NaN)
num_cols = ['Quantity', 'Price Per Unit', 'Total Spent']
for col in num_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# 2. Logical Imputation for Missing Values
# Since Total = Quantity * Price, we can calculate missing values mathematically
df['Total Spent'] = df['Total Spent'].fillna(df['Quantity'] * df['Price Per Unit'])
df['Quantity'] = df['Quantity'].fillna(df['Total Spent'] / df['Price Per Unit'])
df['Price Per Unit'] = df['Price Per Unit'].fillna(df['Total Spent'] / df['Quantity'])

# 3. Clean Categorical Columns (Standardize text and fix spacing)
text_cols = ['Item', 'Payment Method', 'Location']
for col in text_cols:
    # Convert to string, strip extra spaces, and use Title Case for cleaner charts
    df[col] = df[col].astype(str).str.strip().str.title() 
    # Replace literal string 'Unknown' and 'Nan' with actual numpy NaN values
    df[col] = df[col].replace({'Unknown': np.nan, 'Nan': np.nan})

# 4. Standardize Date Formatting
df['Transaction Date'] = pd.to_datetime(df['Transaction Date'], errors='coerce')

# 5. Handle Duplicates and Drop Unsalvageable Rows
duplicates_count = df.duplicated().sum()
print(f"Dropping {duplicates_count} duplicate rows.")
df = df.drop_duplicates()

# Drop rows where critical transaction data is still completely missing
df = df.dropna(subset=['Transaction Date', 'Item', 'Total Spent'])

print(f"Cleaned Shape: {df.shape}")

# ==========================================
# PHASE 3: FEATURE ENGINEERING
# ==========================================
# Extract specific time components for time-series analysis
df['Month'] = df['Transaction Date'].dt.month_name()
df['Day of Week'] = df['Transaction Date'].dt.day_name()

# Order the days of the week logically so charts read Monday-Sunday
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
df['Day of Week'] = pd.Categorical(df['Day of Week'], categories=day_order, ordered=True)

# ==========================================
# PHASE 4: DATA VISUALIZATION
# ==========================================
print("\n--- Generating Visualizations ---")

# Figure 1: Total Revenue by Item (Bar Chart)
plt.figure(figsize=(10, 6))
item_revenue = df.groupby('Item')['Total Spent'].sum().sort_values(ascending=False)
sns.barplot(x=item_revenue.values, y=item_revenue.index, hue=item_revenue.index, palette='viridis', legend=False)
plt.title('Total Revenue by Menu Item', fontsize=16, fontweight='bold')
plt.xlabel('Total Revenue ($)')
plt.ylabel('Menu Item')
plt.tight_layout()
plt.show()

# Figure 2: Daily Transaction Volume (Count Plot)
plt.figure(figsize=(10, 6))
sns.countplot(data=df, x='Day of Week', hue='Day of Week', palette='coolwarm', legend=False)
plt.title('Number of Transactions by Day of the Week', fontsize=16, fontweight='bold')
plt.xlabel('Day of the Week')
plt.ylabel('Number of Transactions')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Figure 3: Outlier Detection in Total Spent (Box Plot)
plt.figure(figsize=(8, 5))
sns.boxplot(x=df['Total Spent'], color='coral', fliersize=5)
plt.title('Distribution of Total Spent per Transaction (Outlier Check)', fontsize=16, fontweight='bold')
plt.xlabel('Total Spent ($)')
plt.tight_layout()
plt.show()

# Figure 4: Revenue Share by Location (Pie Chart)
plt.figure(figsize=(8, 8))
location_revenue = df.groupby('Location')['Total Spent'].sum()
plt.pie(location_revenue, labels=location_revenue.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
plt.title('Revenue Share by Cafe Location', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()

print("\n--- Project Execution Complete ---")