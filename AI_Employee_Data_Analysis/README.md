
------------------------------------------------------------------------

## Prerequisites

-   Python 3.9 or later
-   Visual Studio Code (VS Code)
-   Python extension for VS Code
-   Basic familiarity with running commands in a terminal
-   ChatGPT access for the AI-assisted activities in Projects 2 and 3

Check your Python installation:

``` bash
python --version
```

On some systems, use:

``` bash
python3 --version
```

------------------------------------------------------------------------
# Project -- Employee Data Analysis using Python and AI

## 1. Objective

Read a sample employee dataset from a CSV file, analyze employee
information with Pandas, and generate summary results and charts.

## 2. Technologies

  Technology   Purpose
  ------------ ------------------------------------------------------
  Python       Programming language
  Pandas       Load, clean, group, and analyze data
  NumPy        Numerical operations
  Matplotlib   Create charts and visualizations
  ChatGPT      Help interpret findings and draft a business summary

## 3. Dataset

The project uses `Employee.csv` with these columns:

  Column         Description
  -------------- -------------------------------------
  EmployeeID     Unique sample employee identifier
  EmployeeName   Sample employee name
  Department     Employee department
  Age            Employee age
  Gender         Sample gender value
  Salary         Salary amount in the sample dataset
  Experience     Years of experience
  Location       Employee work location
  Status         Active or Inactive

The sample dataset is fictional and intended for learning.

## 4. Setup

Open the `Project2_Employee_Data_Analysis` folder in VS Code and install
the required libraries:

``` bash
python -m pip install pandas numpy matplotlib
```

Create the `output` folder if it does not already exist.

## 5. Run the analysis

Make sure `Employee.csv` and `employee_analysis.py` are in the project
folder. Run:

``` bash
python employee_analysis.py
```

The program:

1.  Loads the CSV file.
2.  Displays dataset information.
3.  Checks for missing values.
4.  Counts employees.
5.  Calculates department-wise employee counts.
6.  Calculates average salary.
7.  identifies the highest-paid employee.
8.  Calculates average salary by department.
9.  Summarizes active and inactive employees.
10. Creates employee-count and salary-distribution charts.
11. Exports department salary results to CSV.

## 6. Expected output files

Depending on the code version, the `output` folder should contain:

``` text
output/
├── department_chart.png
├── salary_distribution.png
└── department_salary.csv
```

## 7. Using ChatGPT for analysis

Upload `Employee.csv` to ChatGPT and use a prompt such as:

> You are an experienced HR Data Analyst. Analyze the uploaded
> Employee.csv dataset. Report the total employee count, department-wise
> distribution, average salary by department, highest and lowest
> salaries, active versus inactive employee count, and experience
> patterns. Provide evidence-based business observations and potential
> HR risks. Use only the uploaded dataset, state any limitations, and do
> not invent missing information.

Check ChatGPT's calculations against the Python output before using the
findings.

## 8. Learning outcomes

-   Read CSV files using Pandas.
-   Inspect and validate a dataset.
-   Calculate counts, averages, and grouped summaries.
-   Create charts using Matplotlib.
-   Export analysis results.
-   Use Generative AI to help explain data findings.

## 9. Suggested enhancements

-   Add missing-value handling.
-   Check for duplicate employee IDs.
-   Add department and location filters.
-   Create additional charts.
-   Export a complete analysis summary.
-   Build an interactive dashboard using Streamlit.

## 10. Data privacy

Use fictional or approved, anonymized data for practice. Do not upload
real employee names, salaries, or other confidential HR information to
an AI service unless your organization has authorized that use and the
service meets its privacy and security requirements.

