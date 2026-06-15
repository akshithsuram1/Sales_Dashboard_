import pandas as pd

# Read CSV file
df = pd.read_csv("sales_data.csv")

# Show first 5 rows
print("First 5 rows of data:")
print(df.head())

# Show column names
print("\nColumn Names:")
print(df.columns)

import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(8,5))
sns.histplot(df['Total_Sales'], bins=10)

plt.title("Distribution of Total Sales")
plt.xlabel("Total Sales")
plt.ylabel("Frequency")

#plt.show()

plt.figure(figsize=(8,5))
sns.boxplot(x='Product', y='Total_Sales', data=df)

plt.title("Product vs Total Sales")
plt.xlabel("Product")
plt.ylabel("Total Sales")

#plt.show()

region_sales = df.groupby('Region')['Total_Sales'].sum()

plt.figure(figsize=(8,5))
region_sales.plot(kind='bar')

plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")

#plt.show()

numeric = df[['Quantity', 'Price', 'Total_Sales']]

plt.figure(figsize=(8,5))
sns.heatmap(numeric.corr(), annot=True, cmap='coolwarm')

plt.title("Correlation Heatmap")
#plt.show()

product_count = df['Product'].value_counts()

plt.figure(figsize=(8,5))
product_count.plot(
    kind='pie',
    autopct='%1.1f%%'
)

plt.title("Product Distribution")
plt.ylabel("")

#plt.show()

import plotly.express as px

fig = px.bar(
    df,
    x='Product',
    y='Total_Sales',
    color='Region',
    title='Interactive Sales Dashboard'
)

fig.show()