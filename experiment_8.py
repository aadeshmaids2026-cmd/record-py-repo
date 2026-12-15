# Experiment 8: Data Cleaning and EDA
# Using Pandas and Matplotlib

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path


# Load the CSV beside this script. Create a sample CSV if it is missing.
csv_name = "experiment_8_student_performance.csv"
csv_path = Path(__file__).resolve().parent / csv_name

if not csv_path.is_file():
    rows = [
        ["S101", "Aarav", "CSE", 92, 88, 91], ["S102", "Diya", "ECE", 85, 76, 82],
        ["S103", "Kavin", "CSE", 78, 81, 79], ["S104", "Meera", "IT", 96, 93, 95],
        ["S105", "Arjun", "ECE", np.nan, 72, 75], ["S106", "Ishita", "CSE", 89, 84, 87],
        ["S107", "Rohan", "IT", 74, 68, 70], ["S108", "Anaya", "ECE", 91, 90, 92],
        ["S109", "Vikram", "CSE", 83, 77, 80], ["S110", "Sara", "IT", 88, 86, 89],
        ["S111", "Kabir", "ECE", 79, 73, 76], ["S112", "Nisha", "CSE", 95, 94, 97],
        ["S113", "Aditya", "IT", np.nan, 65, 69], ["S114", "Tara", "ECE", 87, 82, 85],
        ["S115", "Neil", "CSE", 81, np.nan, 78], ["S116", "Mira", "IT", 93, 89, 91],
        ["S117", "Dev", "ECE", 76, 71, 74], ["S118", "Kiara", "CSE", 90, 87, 88],
        ["S119", "Om", np.nan, 84, 79, 81], ["S120", "Riya", "IT", 98, 96, np.nan],
        ["S121", "Yash", "ECE", 86, 80, 83],
    ]
    columns = ["Student_ID", "Name", "Department", "Attendance_Percentage",
               "Assignment_Score", "Exam_Score"]
    sample = pd.DataFrame(rows, columns=columns)
    sample = pd.concat([sample, sample.iloc[[0]]], ignore_index=True)
    sample.to_csv(csv_path, index=False)
    print(f"Created sample input CSV: {csv_path}")

df = pd.read_csv(csv_path)

print("----- ORIGINAL DATASET -----")
print(df.head())

print("\nDataset Shape:", df.shape)

print("\n----- MISSING VALUES -----")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

# Handle missing numerical values
num_cols = df.select_dtypes(include=np.number).columns

for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

# Handle missing categorical values
cat_cols = df.select_dtypes(include="object").columns

for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# Remove duplicate records
df.drop_duplicates(inplace=True)

# Calculate average score
df["Average_Score"] = df[
    ["Assignment_Score", "Exam_Score"]
].mean(axis=1)

# Classify student performance
df["Performance"] = pd.cut(
    df["Average_Score"],
    bins=[-1, 50, 70, 85, 100],
    labels=[
        "Needs Improvement",
        "Average",
        "Good",
        "Excellent"
    ]
)

print("\n----- CLEANED DATASET -----")
print(df.head(10))

print("\nCleaned Dataset Shape:", df.shape)

# Statistical analysis
print("\n----- STATISTICAL SUMMARY -----")
print(df.describe().round(2))

# Department-wise analysis
dept_analysis = df.groupby(
    "Department"
)["Exam_Score"].mean()

print("\n----- DEPARTMENT-WISE AVERAGE -----")
print(dept_analysis.round(2))

# Performance distribution
print("\n----- PERFORMANCE DISTRIBUTION -----")
print(df["Performance"].value_counts())

# Visualization 1: Department-wise average score
plt.figure(figsize=(8, 5))

dept_analysis.plot(
    kind="bar",
    color="skyblue",
    edgecolor="black"
)

plt.title("Department-wise Average Exam Score")
plt.xlabel("Department")
plt.ylabel("Average Exam Score")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

plt.show()

# Visualization 2: Student performance distribution
plt.figure(figsize=(8, 5))

df["Performance"].value_counts().plot(
    kind="bar",
    color="orange",
    edgecolor="black"
)

plt.title("Student Performance Distribution")
plt.xlabel("Performance Category")
plt.ylabel("Number of Students")
plt.xticks(rotation=15)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

plt.show()

print("\nData Cleaning and EDA Completed Successfully!")
