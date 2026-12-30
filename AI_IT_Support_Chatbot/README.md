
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

# Project -- Employee Salary Calculator

## 1. Objective

Create a Python program that calculates an employee's gross salary,
total deductions, and net salary using salary components entered by the
user.

## 2. Salary components

The program accepts:

-   Employee name and employee ID
-   Basic salary
-   House Rent Allowance (HRA)
-   Travel allowance
-   Medical allowance
-   Tax deduction
-   Provident Fund (PF) deduction

## 3. Calculation logic

``` text
Gross Salary = Basic Salary + HRA
               + Travel Allowance + Medical Allowance

Total Deductions = Tax Deduction + PF Deduction

Net Salary = Gross Salary - Total Deductions
```

## 4. Setup and execution

1.  Open the `Project1_Employee_Salary_Calculator` folder in VS Code.
2.  Open the VS Code terminal.
3.  Run the program:

``` bash
python salary_calculator.py
```

4.  Enter the employee details and salary amounts when prompted.
5.  Review the salary summary displayed in the terminal.

## 5. Example

Using these illustrative values:

  Component                 Amount
  ------------------- ------------
  Basic salary              50,000
  HRA                       15,000
  Travel allowance           3,000
  Medical allowance          2,000
  Gross salary              70,000
  Tax deduction              5,000
  PF deduction               3,000
  **Net salary**        **62,000**

These figures are examples only. The program does not calculate
statutory tax or payroll deductions.

## 6. Learning outcomes

-   Use Python variables and data types.
-   Collect information using `input()`.
-   Convert input into numeric values.
-   Perform arithmetic calculations.
-   Display formatted output.
-   Practice improving a program with functions and input validation.

## 7. Suggested enhancements

-   Validate that salary amounts are not negative.
-   Handle invalid numeric input.
-   Format amounts to two decimal places.
-   Separate calculations into reusable functions.
-   Save salary results to a CSV file.
-   Add a menu to calculate salaries for multiple employees.

## 8. Using ChatGPT

Ask ChatGPT to review the code, explain it line by line, add input
validation, refactor it using functions, and show how to save salary
details to CSV.

Do not use this learning program as a production payroll system without
appropriate tax, legal, security, and payroll validation.

------------------------------------------------------------------------
