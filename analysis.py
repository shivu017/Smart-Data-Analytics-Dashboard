import pandas as pd
import matplotlib.pyplot as plt

# Load dataset (you can use any CSV file)
data = {
    "Student": ["A", "B", "C", "D", "E"],
    "Marks": [75, 85, 60, 90, 70],
    "Hours_Studied": [3, 5, 2, 6, 4]
}

df = pd.DataFrame(data)

# Display dataset
print("Dataset:\n", df)

# Basic statistics
print("\nStatistics:\n", df.describe())

# Plot: Marks vs Students
plt.figure()
plt.bar(df["Student"], df["Marks"])
plt.title("Student Marks Analysis")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# Plot: Hours vs Marks
plt.figure()
plt.scatter(df["Hours_Studied"], df["Marks"])
plt.title("Study Hours vs Marks")
plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.show()
