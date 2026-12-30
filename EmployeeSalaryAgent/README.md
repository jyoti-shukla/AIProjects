# Employee Salary Report Generator

A Python project that reads employee records from an Excel workbook, validates the required columns, filters employees whose salary is greater than a configurable threshold, and exports the qualifying records to a CSV report.

## Features

- Reads employee data from an `.xlsx` Excel file using pandas.
- Checks that the required `Name` and `Salary` columns are present.
- Converts salary values to numeric values and skips rows with missing or invalid salaries.
- Filters employees whose salary is **greater than** the configured threshold.
- Creates the output directory when it does not already exist.
- Writes the results to a CSV file.
- Logs progress, warnings, and errors.

## Project structure

Create the following folder structure:

```text
employee-salary-report/
├── employee_salary_report.py
├── README.md
├── requirements.txt
└── data/
    └── employees.xlsx
```

After a successful run, the output file will be created here:

```text
data/
└── employee_salary_report.csv
```

## Requirements

- Python 3.9 or later
- pandas
- openpyxl (Excel `.xlsx` reader used by pandas)

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Prepare the input Excel file

Create `data/employees.xlsx` with these two required column headings:

| Name | Salary |
|---|---:|
| Alex Johnson | 25000 |
| Priya Patel | 18000 |
| Michael Brown | 42000 |
| Sara Wilson | 20000 |
| David Lee | 31000 |

The column names must be exactly `Name` and `Salary`. Additional columns are allowed, but the generated report contains only these two columns.

## Configuration

At the top of `employee_salary_report.py`, update the salary threshold if required:

```python
SALARY_THRESHOLD = 20000
```

The current filtering condition is:

```python
df["Salary"] > threshold
```

This means employees earning exactly 20,000 are not included when the threshold is 20,000. Change `>` to `>=` if the threshold should be inclusive.

## Run the project

1. Open a terminal in the project folder.
2. Install the dependencies using the command above.
3. Confirm that `data/employees.xlsx` exists and contains the required columns.
4. Run:

```bash
python employee_salary_report.py
```

On Windows, if `python` is not recognized, try:

```bash
py employee_salary_report.py
```

## Expected output

With the sample data and a threshold of 20,000, the generated `data/employee_salary_report.csv` will contain:

```csv
Name,Salary
Alex Johnson,25000
Michael Brown,42000
David Lee,31000
```

The program also logs information about reading the workbook, skipped invalid salary values, and the number of qualifying employees.

## Validation and error handling

- A negative threshold raises a `ValueError`.
- A missing input workbook raises a `FileNotFoundError`.
- Missing `Name` or `Salary` columns raise a `ValueError`.
- Blank or non-numeric salary values are skipped and logged as warnings.
- Unexpected errors are logged with traceback details.

If the workbook is empty or no employee meets the salary condition, the program logs a message and does not create a new report.

## Important code correction

In the input-file existence check inside `build_salary_report()`, use the function argument `input_file`, not the global constant `INPUT_FILE`.

Replace:

```python
if not INPUT_FILE.exists():
```

with:

```python
if not input_file.exists():
```

This ensures the function checks the file path passed to it and makes the function reusable and easier to test.

## Output

The report is saved to:

```text
data/employee_salary_report.csv
```

You can open the CSV file in Microsoft Excel, Google Sheets, or any text editor.

## License

Add a license to this repository if you plan to distribute or reuse the project publicly.
