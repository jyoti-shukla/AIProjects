
from pathlib import Path
import logging

import pandas as pd


# --------------------------------------------------
# Configuration
# --------------------------------------------------

# Get the directory containing the current Python script.
BASE_DIR = Path(__file__).resolve().parent

# Build absolute paths relative to the project directory.
INPUT_FILE = BASE_DIR / "data" / "employees.xlsx"
OUTPUT_FILE = BASE_DIR / "data" / "employee_salary_report.csv"

# Minimum salary required to qualify for the report.
SALARY_THRESHOLD = 20000

# Columns that must exist in the input Excel file.
REQUIRED_COLUMNS = {"Name", "Salary"}


# --------------------------------------------------
# Logging Configuration
# --------------------------------------------------

# Configure logging to display timestamps, log levels,
# and meaningful messages during program execution.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# --------------------------------------------------
# Main Business Logic
# --------------------------------------------------

def build_salary_report(
    input_file: Path,
    output_file: Path,
    threshold: float
) -> None:
    """
    Read employee data from an Excel file, filter employees
    whose salaries exceed the specified threshold, and save
    the qualifying records into a CSV report.

    Args:
        input_file: Path to the source Excel file.
        output_file: Path where the CSV report will be saved.
        threshold: Minimum salary required to qualify.

    Returns:
        None

    Raises:
        FileNotFoundError: If the input Excel file does not exist.
        ValueError: If required columns are missing or the
                    threshold is invalid.
    """

    # Validate the salary threshold before processing.
    if threshold < 0:
        raise ValueError("Salary threshold cannot be negative.")

    # Check whether the input file exists.
    if not INPUT_FILE.exists(): raise FileNotFoundError(
        f"Excel file not found at: {INPUT_FILE}\n"
        f"Current working directory: {Path.cwd()}"
    )

    logger.info("Reading employee data from %s", input_file)

    # Load employee records from the Excel spreadsheet.
    df = pd.read_excel(input_file)

    # Stop processing if the Excel file contains no records.
    if df.empty:
        logger.warning("The input Excel file contains no employee records.")
        return

    # Check whether all mandatory columns are available.
    missing_columns = REQUIRED_COLUMNS - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required column(s): "
            f"{', '.join(sorted(missing_columns))}"
        )

    # Convert salary values into numeric format.
    # Invalid or missing salary values are converted to NaN.
    df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")

    # Identify records with missing or invalid salary values.
    invalid_records = df[df["Salary"].isna()]

    # Log a warning instead of stopping the entire process.
    if not invalid_records.empty:
        logger.warning(
            "Skipped %d employee record(s) with missing or invalid salary.",
            len(invalid_records)
        )

    # Remove records with invalid salary values.
    valid_records = df.dropna(subset=["Salary"])

    # Filter employees earning more than the specified threshold.
    qualifying_employees = valid_records.loc[
        valid_records["Salary"] > threshold,
        ["Name", "Salary"]
    ].copy()

    # Handle the case where no employee meets the salary criteria.
    if qualifying_employees.empty:
        logger.info(
            "No employees earn more than %.2f.", threshold
        )
        return

    # Create the output directory if it does not already exist.
    output_file.parent.mkdir(parents=True, exist_ok=True)

    # Export qualifying employee records to a CSV file.
    qualifying_employees.to_csv(output_file, index=False)

    # Log the report generation summary.
    logger.info(
        "Salary report generated successfully. "
        "Saved %d qualifying employee(s) out of %d total record(s).",
        len(qualifying_employees),
        len(df)
    )

    logger.info("Output file: %s", output_file)


# --------------------------------------------------
# Application Entry Point
# --------------------------------------------------

if __name__ == "__main__":

    try:
        # Execute the salary report generation process.
        build_salary_report(
            INPUT_FILE,
            OUTPUT_FILE,
            SALARY_THRESHOLD
        )

    except FileNotFoundError as error:
        logger.error("%s", error)

    except ValueError as error:
        logger.error("Data validation error: %s", error)

    except PermissionError as error:
        logger.error("Permission denied: %s", error)

    except Exception:
        # Log unexpected errors with traceback information.
        logger.exception("An unexpected error occurred.")
