import pandas as pd

# -----------------------
# Load Data
# -----------------------
print("\nLoading Dataset...")

df = pd.read_csv("data/raw/student_performance.csv")

print("\nFirst 5 Rows:")
print(df.head())

# -----------------------
# Explore Data
# -----------------------
print("\nDataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

print("\nColumns:")
print(df.columns)

# -----------------------
# Cleaning Data
# -----------------------
print("\nCleaning Column Names...")

df.columns = df.columns.str.strip() #It removes extra spaces from the beginning and end of column names.

print("\nUpdated Columns:")
print(df.columns)

# -----------------------
# Filtering Data
# -----------------------
print("\nStudents Studying More Than 7 Hours")

high_study = df[df["Hours Studied"] > 7]
print(high_study.head())

# -----------------------
# Grouping Data
# -----------------------
print("\nAverage Performance Based on Extracurricular Activities")

avg_perf = df.groupby("Extracurricular Activities")["Performance Index"].mean()
print(avg_perf)

# -----------------------
# Creating New Columns
# -----------------------
print("\nCreating New Column: Study Efficiency")

df["Study Efficiency"] = df["Performance Index"] / df["Hours Studied"]

print(df.head())

# -----------------------
# Save Processed Data
# -----------------------
print("\nSaving Processed Dataset...")

df.to_csv("data/processed/student_performance_cleaned.csv", index=False)

print("\n🎉 Day 2 Task Completed Successfully")
