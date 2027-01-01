# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("mobile.csv")

# Display first 5 rows
print(df.head())

# 1. Extract columns as NumPy arrays
ram = np.array(df["RAM"])
price = np.array(df["Price"])

print("RAM:", ram)
print("Price:", price)

# 2. Detect missing values
print("Missing RAM:", df["RAM"].isnull().sum())
print("Missing Price:", df["Price"].isnull().sum())

# 3. Fill missing Price with median
median_price = df["Price"].median()
df["Price"] = df["Price"].fillna(median_price)

print("Updated Price:")
print(df["Price"])

# 4. Rank mobile phones by Price
df["Rank"] = df["Price"].rank(ascending=False)

print(df.sort_values("Rank"))

# 5. Scatter plot
plt.scatter(df["RAM"], df["Price"])

plt.xlabel("RAM")
plt.ylabel("Price")
plt.title("RAM vs Mobile Price")

plt.grid()
plt.show()
