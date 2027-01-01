# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("shopping.csv")

# Display dataset
print(df.head())

# 1. Extract columns as NumPy arrays
purchase = np.array(df["PurchaseAmount"])
discount = np.array(df["Discount"])

print("Purchase Amount:", purchase)
print("Discount:", discount)

# 2. Detect missing values
print("Missing Purchase:", df["PurchaseAmount"].isnull().sum())
print("Missing Discount:", df["Discount"].isnull().sum())

# 3. Fill missing Discount with median
median_discount = df["Discount"].median()
df["Discount"] = df["Discount"].fillna(median_discount)

print("Updated Discount:")
print(df["Discount"])

# 4. Rank customers by PurchaseAmount
df["Rank"] = df["PurchaseAmount"].rank(ascending=False)

print(df.sort_values("Rank"))

# 5. Scatter plot
plt.scatter(df["PurchaseAmount"], df["Discount"])

plt.xlabel("Purchase Amount")
plt.ylabel("Discount")
plt.title("Purchase Amount vs Discount")

plt.grid()
plt.show()
