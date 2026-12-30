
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

# Project -- AI-powered Project Status Reporting

## 1. Objective

Use project information, Python, and ChatGPT to prepare a professional
project status report for project managers, PMO analysts, and senior
management.

## 2. Business scenario

A company is implementing an Employee Management System. The project
team provides updates on progress, milestones, risks, issues, budget,
and management support required.

The goal is to organize these updates and use ChatGPT to help produce a
concise management-ready report.

## 3. Project information

The sample project update file, `project_updates.txt`, should contain:

-   Project name and project manager
-   Reporting period
-   Project objective and dates
-   Overall progress
-   Milestone dates and statuses
-   Key risks
-   Current issues
-   Budget information
-   Management decisions or support required

Use the sample information supplied with the project exercise.

## 4. Setup and execution

Open the `Project3_AI_Project_Status_Report` folder in VS Code.

The Python milestone script uses Pandas. Install it if necessary:

``` bash
python -m pip install pandas
```

Run:

``` bash
python project_report.py
```

The script displays the milestone table and saves:

``` text
milestone_report.csv
```

## 5. Generate the management report with ChatGPT

Copy the contents of `project_updates.txt` into ChatGPT and use this
prompt:

> You are an experienced Project Management Office (PMO) Analyst.
> Analyze the project information provided and prepare a professional
> management-ready Project Status Report.
>
> Include:
>
> 1.  Executive Summary
> 2.  Overall Project Health (Green / Amber / Red)
> 3.  Project Progress Summary
> 4.  Milestone Analysis
> 5.  Key Project Risks
> 6.  Current Issues and Business Impact
> 7.  Management Decisions Required
> 8.  Recommended Corrective Actions
> 9.  Next Steps and Priorities
>
> Use only the information provided. Do not invent missing information.
> Clearly distinguish risks from current issues, highlight milestone
> delays, identify decisions required, and provide actionable
> recommendations. Explain any assumptions or information gaps that
> affect the health assessment.

## 6. Expected report sections

The generated report should cover:

  Section              What to review
  -------------------- ----------------------------------------------------
  Executive Summary    Overall position and major developments
  Project Health       RAG status and supporting reasons
  Progress             Reported completion and work performed
  Milestones           Planned dates, actual dates, and forecasts
  Risks                Potential future events that could affect delivery
  Issues               Problems that have already occurred
  Decisions Required   Actions or approvals needed from management
  Corrective Actions   Actions, owners, and target dates where known
  Next Steps           Immediate priorities and follow-up activities

## 7. Learning outcomes

-   Structure project updates.
-   Work with project milestone data using Pandas.
-   Identify risks, issues, and dependencies.
-   Use ChatGPT for executive summaries and management reporting.
-   Review AI-generated recommendations critically.
-   Improve the quality and consistency of PMO reporting.

## 8. Suggested enhancements

-   Read project updates from Excel.
-   Compare planned and actual milestone dates.
-   Identify overdue milestones using a reporting date.
-   Add project health rules based on organizational governance
    criteria.
-   Generate reports in PDF or Word format.
-   Build a Streamlit dashboard.
-   Integrate an AI API after validating the manual workflow.

## 9. Important reporting considerations

Do not assign a definitive Green, Amber, or Red status without an agreed
health-assessment framework and sufficient evidence. Validate schedule
and budget performance against approved baselines. AI-generated
summaries and recommendations must be reviewed by the responsible
project or PMO professional.

------------------------------------------------------------------------

## General troubleshooting

### Python command is not recognized

Confirm that Python is installed and available on your system PATH. On
Windows, try:

``` bash
py --version
py salary_calculator.py
```

### ModuleNotFoundError

Install the missing library. For example:

``` bash
python -m pip install pandas numpy matplotlib
```

### CSV file not found

Check that the CSV file is in the folder from which you are running the
script. In VS Code, open the correct project folder before running the
command.

### Matplotlib cannot save a chart

Check that the `output` directory exists before calling `plt.savefig()`.

### Invalid numeric input

For Project 1, enter numeric values when prompted. The basic exercise
can be enhanced with `try`/`except` input validation.

------------------------------------------------------------------------

## Suggested learning sequence

1.  Complete Project 1 and understand Python input, variables, and
    calculations.
2.  Complete Project 2 and understand CSV files, Pandas, and data
    visualization.
3.  Complete Project 3 and practice AI-assisted PMO reporting.
4.  Improve the projects with input validation, automation, and better
    reporting.
5.  Add screenshots, sample outputs, and project explanations to your
    GitHub repository.
------------------------------------------------------------------------