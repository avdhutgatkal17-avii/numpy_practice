# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("students.csv")

# Display first 5 rows
print(df.head())

# 1. Extract columns as NumPy arrays
study = np.array(df["StudyHours"])
marks = np.array(df["Marks"])

print("Study Hours:", study)
print("Marks:", marks)

# 2. Detect missing values
print("Missing StudyHours:", df["StudyHours"].isnull().sum())
print("Missing Marks:", df["Marks"].isnull().sum())

# 3. Fill missing Marks with median
median_marks = df["Marks"].median()
df["Marks"] = df["Marks"].fillna(median_marks)

print("Updated Marks:")
print(df["Marks"])

# 4. Rank students by Marks
df["Rank"] = df["Marks"].rank(ascending=False)

print(df.sort_values("Rank"))

# 5. Scatter plot
plt.scatter(df["StudyHours"], df["Marks"])

plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")

plt.grid()
plt.show()
