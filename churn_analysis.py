import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Dataset Overview
print("First 5 Rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

import os

# Create images folder if it doesn't exist
os.makedirs("images", exist_ok=True)

# Contract Type vs Churn
plt.figure(figsize=(8,5))
sns.countplot(data=df, x='Contract', hue='Churn')
plt.title("Contract Type vs Churn")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("images/contract_vs_churn.png")
plt.show()

# Tenure vs Churn
plt.figure(figsize=(8,5))
sns.boxplot(x='Churn', y='tenure', data=df)
plt.title("Tenure vs Churn")
plt.tight_layout()
plt.savefig("images/tenure_vs_churn.png")
plt.show()

# Monthly Charges vs Churn
plt.figure(figsize=(8,5))
sns.boxplot(x='Churn', y='MonthlyCharges', data=df)
plt.title("Monthly Charges vs Churn")
plt.tight_layout()
plt.savefig("images/monthlycharges_vs_churn.png")
plt.show()

# Payment Method vs Churn
plt.figure(figsize=(10,5))
pd.crosstab(
    df['PaymentMethod'],
    df['Churn']
).plot(kind='bar')

plt.title("Payment Method vs Churn")
plt.ylabel("Customer Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("images/paymentmethod_vs_churn.png")
plt.show()

plt.figure(figsize=(6,6))
df['Churn'].value_counts().plot(
    kind='pie',
    autopct='%1.1f%%'
)
plt.title("Customer Churn Distribution")
plt.ylabel("")
plt.savefig("images/churn_distribution.png")
plt.show()

# Cohort Analysis (Contract-wise Churn)
print("\nContract-wise Churn Percentage:")
contract_churn = pd.crosstab(
    df['Contract'],
    df['Churn'],
    normalize='index'
) * 100

print(contract_churn)

# Customer Lifetime Analysis
avg_tenure = df['tenure'].mean()
avg_monthly_charge = df['MonthlyCharges'].mean()

clv = avg_tenure * avg_monthly_charge

print("\nCustomer Lifetime Analysis")
print("Average Tenure:", round(avg_tenure, 2))
print("Average Monthly Charge:", round(avg_monthly_charge, 2))
print("Approximate Customer Lifetime Value (CLV):", round(clv, 2))

print("\nAnalysis Completed Successfully!")