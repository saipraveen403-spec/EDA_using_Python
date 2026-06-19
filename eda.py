import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_excel("cleaned_dataset.xlsx")
 
# Basic Information
print("Dataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Info:")
print(df.info())

# Statistical Summary
print("\nStatistical Summary:")
print(df.describe())

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Top Products
print("\nTop Products:")
print(df['Product'].value_counts())

# Total Sales by Product

sales_by_product = df.groupby('Product')['TotalPrice'].sum()

print("\nSales by Product:")
print(sales_by_product)

# Plot Sales by Product


sales_by_product.plot(kind='bar')

plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales")

plt.tight_layout()
plt.show()

# Outlier Detection
plt.boxplot(df['TotalPrice'])

plt.title("Outlier Detection - TotalPrice")

plt.show()

# Correlation

correlation = df.corr(numeric_only=True)
print("\nCorrelation Matrix:")
print(correlation)
print("\nEDA Completed Successfully!")