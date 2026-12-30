
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# ----------------------------------
# STEP 1: Define file locations
# ----------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "employee_data.csv"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)

# ----------------------------------
# STEP 2: Read employee dataset
# ----------------------------------

df = pd.read_csv(DATA_FILE)

print("\nEmployee Dataset Loaded Successfully!")
print("\nFirst 5 Records:")
print(df.head())

# ----------------------------------
# STEP 3: Validate required columns
# ----------------------------------

required_columns = [
    "EmployeeID",
    "Department",
    "Age",
    "ExperienceYears",
    "Salary",
    "PerformanceRating",
    "TrainingHours",
    "Attrition"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    raise ValueError(f"Missing columns: {missing_columns}")

if df.empty:
    raise ValueError("Employee dataset is empty.")

# ----------------------------------
# STEP 4: Clean employee data
# ----------------------------------

df = df.drop_duplicates(subset=["EmployeeID"])

numeric_columns = [
    "Age",
    "ExperienceYears",
    "Salary",
    "PerformanceRating",
    "TrainingHours"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["Department"] = df["Department"].astype("string").str.strip()
df["Attrition"] = df["Attrition"].astype("string").str.strip().str.title()

if df[required_columns].isnull().any().any():
    raise ValueError(
        "Missing or invalid values found. Please review the dataset."
    )

if not df["Attrition"].isin(["Yes", "No"]).all():
    raise ValueError("Attrition must contain Yes or No.")

if not df["PerformanceRating"].between(1, 5).all():
    raise ValueError("PerformanceRating must be between 1 and 5.")

if (df[["Age", "ExperienceYears", "Salary", "TrainingHours"]] < 0).any().any():
    raise ValueError("Negative values found in employee data.")

if (df["ExperienceYears"] > df["Age"]).any():
    raise ValueError("Experience cannot exceed employee age.")

print("\nData Cleaning Completed!")

# ----------------------------------
# STEP 5: Basic employee statistics
# ----------------------------------

total_employees = len(df)

average_age = np.mean(df["Age"])
average_salary = np.mean(df["Salary"])
average_experience = np.mean(df["ExperienceYears"])

attrition_count = (df["Attrition"] == "Yes").sum()

attrition_rate = (
    attrition_count / total_employees
) * 100

print("\nEMPLOYEE SUMMARY")
print("----------------------------")

print("Total Employees:", total_employees)
print("Average Age:", round(average_age, 2))
print("Average Salary:", round(average_salary, 2))
print("Average Experience:", round(average_experience, 2))
print("Attrition Rate:", round(attrition_rate, 2), "%")

# ----------------------------------
# STEP 6: Department-wise analysis
# ----------------------------------

department_summary = df.groupby("Department").agg(
    Employee_Count=("EmployeeID", "count"),
    Average_Salary=("Salary", "mean"),
    Average_Experience=("ExperienceYears", "mean"),
    Average_Performance=("PerformanceRating", "mean")
).round(2)

print("\nDEPARTMENT SUMMARY")
print("----------------------------")
print(department_summary)

department_summary.to_csv(
    OUTPUT_DIR / "department_summary.csv"
)

# ----------------------------------
# STEP 7: Attrition analysis
# ----------------------------------

department_attrition = (
    df.assign(
        Left=df["Attrition"].eq("Yes").astype(int)
    )
    .groupby("Department")
    .agg(
        Employees=("EmployeeID", "count"),
        Employees_Left=("Left", "sum"),
        Attrition_Rate=("Left", "mean")
    )
)

department_attrition["Attrition_Rate"] *= 100

department_attrition = department_attrition.round(2)

print("\nDEPARTMENT ATTRITION")
print("----------------------------")
print(department_attrition)

department_attrition.to_csv(
    OUTPUT_DIR / "department_attrition.csv"
)

# ----------------------------------
# STEP 8: Correlation analysis
# ----------------------------------

correlation = df[
    ["Age", "ExperienceYears", "Salary",
     "PerformanceRating", "TrainingHours"]
].corr().round(2)

print("\nCORRELATION ANALYSIS")
print("----------------------------")
print(correlation)

correlation.to_csv(
    OUTPUT_DIR / "correlation_analysis.csv"
)

# ----------------------------------
# STEP 9: Find department comparisons
# ----------------------------------

highest_salary_department = (
    department_summary["Average_Salary"].idxmax()
)

lowest_salary_department = (
    department_summary["Average_Salary"].idxmin()
)

highest_attrition_department = (
    department_attrition["Attrition_Rate"].idxmax()
)

# ----------------------------------
# STEP 10: Create visualizations
# ----------------------------------

# Chart 1: Employees by department

department_summary["Employee_Count"].plot(
    kind="bar",
    title="Employee Count by Department"
)

plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "employee_count.png")
plt.close()

# Chart 2: Average salary by department

department_summary["Average_Salary"].plot(
    kind="bar",
    title="Average Salary by Department"
)

plt.xlabel("Department")
plt.ylabel("Average Salary (USD)")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "average_salary.png")
plt.close()

# Chart 3: Attrition rate by department

department_attrition["Attrition_Rate"].plot(
    kind="bar",
    title="Attrition Rate by Department"
)

plt.xlabel("Department")
plt.ylabel("Attrition Rate (%)")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "attrition_rate.png")
plt.close()

# Chart 4: Experience vs Salary

plt.scatter(
    df["ExperienceYears"],
    df["Salary"]
)

plt.title("Employee Experience vs Salary")
plt.xlabel("Experience (Years)")
plt.ylabel("Salary (USD)")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "experience_salary.png")
plt.close()

# ----------------------------------
# STEP 11: Generate AI input summary
# ----------------------------------

ai_summary = f"""
EMPLOYEE DATA ANALYSIS

Total Employees: {total_employees}

Average Age: {average_age:.2f}
Average Salary: ${average_salary:,.2f}
Average Experience: {average_experience:.2f} years

Total Employees Who Left: {attrition_count}
Overall Attrition Rate: {attrition_rate:.2f}%

DEPARTMENT SUMMARY:

{department_summary.to_string()}

DEPARTMENT ATTRITION:

{department_attrition.to_string()}

CORRELATION ANALYSIS:

{correlation.to_string()}

Highest Average Salary Department:
{highest_salary_department}

Lowest Average Salary Department:
{lowest_salary_department}

Highest Attrition Rate Department:
{highest_attrition_department}

Please analyze these results and provide business insights.
"""

(OUTPUT_DIR / "ai_analysis_input.txt").write_text(
    ai_summary,
    encoding="utf-8"
)

# ----------------------------------
# STEP 12: Save basic report
# ----------------------------------

report = f"""
EMPLOYEE DATA ANALYSIS REPORT

Total Employees: {total_employees}
Average Age: {average_age:.2f}
Average Salary: ${average_salary:,.2f}
Average Experience: {average_experience:.2f} years

Attrition Rate: {attrition_rate:.2f}%

Highest Salary Department:
{highest_salary_department}

Lowest Salary Department:
{lowest_salary_department}

Highest Attrition Department:
{highest_attrition_department}

Department Summary:
{department_summary.to_string()}

Department Attrition:
{department_attrition.to_string()}

Correlation:
{correlation.to_string()}
"""

(OUTPUT_DIR / "employee_analysis_report.txt").write_text(
    report,
    encoding="utf-8"
)

# ----------------------------------
# FINAL MESSAGE
# ----------------------------------

print("\nAll Analysis Completed Successfully!")
print("Check the output folder for reports and charts.")
