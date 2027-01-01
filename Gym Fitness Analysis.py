# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("gym.csv")

# Display first 5 rows
print(df.head())

# 1. Extract columns as NumPy arrays
workout = np.array(df["WorkoutHours"])
calories = np.array(df["CaloriesBurned"])

print("Workout Hours:", workout)
print("Calories Burned:", calories)

# 2. Detect missing values
print("Missing WorkoutHours:", df["WorkoutHours"].isnull().sum())
print("Missing CaloriesBurned:", df["CaloriesBurned"].isnull().sum())

# 3. Fill missing CaloriesBurned with median
median_calories = df["CaloriesBurned"].median()
df["CaloriesBurned"] = df["CaloriesBurned"].fillna(median_calories)

print("Updated Calories:")
print(df["CaloriesBurned"])

# 4. Rank members by CaloriesBurned
df["Rank"] = df["CaloriesBurned"].rank(ascending=False)

print(df.sort_values("Rank"))

# 5. Scatter plot
plt.scatter(df["WorkoutHours"], df["CaloriesBurned"])

plt.xlabel("Workout Hours")
plt.ylabel("Calories Burned")
plt.title("Workout Hours vs Calories Burned")

plt.grid()
plt.show()
