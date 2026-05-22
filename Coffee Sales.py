

import pandas as pd
import matplotlib.pyplot as plt

#Load dataset
df = pd.read_csv(df = pd.read_csv(r"C:\Users\ELCOT\OneDrive\Documents\Coffee Dataset\index_2.csv"))

# Display dataset
print("FIRST 5 ROWS")
print(df.head())

print("\nDATASET INFO")
print(df.info())

print("\nMISSING VALUES")
print(df.isnull().sum())

# Remove missing values
df = df.dropna()

# Convert date and time columns
df['date'] = pd.to_datetime(df['date'])
df['datetime'] = pd.to_datetime(df['datetime'])

# ---------------- TOTAL ANALYTICS ----------------

# Total sales
print("\nTOTAL SALES")
print(df['money'].sum())

# Average sales
print("\nAVERAGE SALES")
print(df['money'].mean())

# Highest sale
print("\nHIGHEST SALE")
print(df['money'].max())

# Lowest sale
print("\nLOWEST SALE")
print(df['money'].min())

# ---------------- COFFEE ANALYSIS ----------------

print("\nCOFFEE SALES COUNT")
print(df['coffee_name'].value_counts())

print("\nREVENUE BY COFFEE")
coffee_revenue = df.groupby('coffee_name')['money'].sum()
print(coffee_revenue.sort_values(ascending=False))

# ---------------- PAYMENT ANALYSIS ----------------

print("\nPAYMENT METHOD COUNT")
print(df['cash_type'].value_counts())

# ---------------- DAILY SALES ----------------

daily_sales = df.groupby('date')['money'].sum()

print("\nDAILY SALES")
print(daily_sales)

# ---------------- HOURLY SALES ----------------

df['hour'] = df['datetime'].dt.hour

hour_sales = df.groupby('hour')['money'].sum()

print("\nHOURLY SALES")
print(hour_sales)

# ---------------- VISUALIZATION ----------------

# Daily sales line chart
plt.figure(figsize=(10,5))
daily_sales.plot(kind='line')
plt.title("Daily Sales")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.show()

# Coffee sales bar chart
plt.figure(figsize=(10,5))
df['coffee_name'].value_counts().plot(kind='bar')
plt.title("Coffee Sales Count")
plt.xlabel("Coffee Name")
plt.ylabel("Count")
plt.show()

# Payment method pie chart
plt.figure(figsize=(6,6))
df['cash_type'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Payment Method")
plt.ylabel("")
plt.show()

# Hourly sales bar chart
plt.figure(figsize=(10,5))
hour_sales.plot(kind='bar')
plt.title("Hourly Sales")
plt.xlabel("Hour")
plt.ylabel("Sales")
plt.show()           
