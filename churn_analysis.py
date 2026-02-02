import pandas as pd

df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Convert TotalCharges to numeric
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')

# Check missing values again
print(df.isnull().sum())

# Remove rows with missing TotalCharges
df = df.dropna()

print(df.info())

import matplotlib.pyplot as plt

# Churn count
churn_counts = df['Churn'].value_counts()
print(churn_counts)

churn_counts.plot(kind='bar')
plt.title("Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Count")
plt.show()

# Churn by Contract type
contract_churn = pd.crosstab(df['Contract'], df['Churn'])
print(contract_churn)

contract_churn.plot(kind='bar')
plt.title("Churn by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Count")
plt.show()

# Monthly charges vs churn
df.boxplot(column='MonthlyCharges', by='Churn')
plt.title("Monthly Charges vs Churn")
plt.suptitle("")
plt.xlabel("Churn")
plt.ylabel("Monthly Charges")
plt.show()

# Tenure vs churn
df.boxplot(column='tenure', by='Churn')
plt.title("Tenure vs Churn")
plt.suptitle("")
plt.xlabel("Churn")
plt.ylabel("Tenure (months)")
plt.show()
