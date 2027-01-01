# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("employee.csv")

# Display dataset
print(df.head())

# 1. Extract columns as NumPy arrays
experience = np.array(df["Experience"])
salary = np.array(df["Salary"])

print("Experience:", experience)
print("Salary:", salary)

# 2. Detect missing values
print("Missing Experience:", df["Experience"].isnull().sum())
print("Missing Salary:", df["Salary"].isnull().sum())

# 3. Fill missing Salary with median
median_salary = df["Salary"].median()
df["Salary"] = df["Salary"].fillna(median_salary)

print("Updated Salary:")
print(df["Salary"])

# 4. Rank employees by Salary
df["Rank"] = df["Salary"].rank(ascending=False)

print(df.sort_values("Rank"))

# 5. Scatter plot
plt.scatter(df["Experience"], df["Salary"])

plt.xlabel("Experience")
plt.ylabel("Salary")
plt.title("Experience vs Salary")

plt.grid()
plt.show()
