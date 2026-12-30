
import pandas as pd
from pathlib import Path

# Step 1: Read project data
file_path = Path("project_data.csv")

df = pd.read_csv(file_path)

# Step 2: Validate required columns
required_columns = [
    "project_name",
    "project_manager",
    "reporting_date",
    "overall_status",
    "percent_complete",
    "next_milestone",
    "milestone_due_date",
    "milestone_status",
    "risks",
    "issues",
    "decisions_needed"
]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    raise ValueError(f"Missing columns: {missing}")

if df.empty:
    raise ValueError("No project data found.")

# Step 3: Create output folder
output_folder = Path("output")
output_folder.mkdir(exist_ok=True)

# Step 4: Process each project
for index, project in df.iterrows():

    project_name = str(project["project_name"])
    manager = str(project["project_manager"])

    reporting_date = pd.to_datetime(
        project["reporting_date"], errors="raise"
    )

    milestone_due = pd.to_datetime(
        project["milestone_due_date"], errors="raise"
    )

    status = str(project["overall_status"]).strip().title()
    milestone_status = str(
        project["milestone_status"]
    ).strip().title()

    progress = float(project["percent_complete"])

    # Step 5: Validate project status
    if status not in ["Green", "Amber", "Red"]:
        raise ValueError("Status must be Green, Amber or Red.")

    if not 0 <= progress <= 100:
        raise ValueError("Progress must be between 0 and 100.")

    # Step 6: Check overdue milestone
    overdue = (
        milestone_due.date() < reporting_date.date()
        and milestone_status != "Completed"
    )

    if overdue:
        milestone_alert = "OVERDUE"
    else:
        milestone_alert = "No overdue milestone detected"

    # Step 7: Prepare project summary
    summary = f"""
AI PROJECT STATUS REPORT - INPUT

Project Name: {project_name}
Project Manager: {manager}
Reporting Date: {reporting_date.date()}

Overall Project Status: {status}
Project Completion: {progress}%

Next Milestone: {project['next_milestone']}
Milestone Due Date: {milestone_due.date()}
Milestone Status: {milestone_status}

Milestone Alert: {milestone_alert}

Project Risks:
{project['risks']}

Project Issues:
{project['issues']}

Management Decisions Required:
{project['decisions_needed']}

IMPORTANT:
The official project status is provided by the project manager.
Use the information above to analyze project health.
Do not invent missing information.
"""

    # Step 8: Save AI input
    safe_name = "".join(
        c if c.isalnum() or c in "-_" else "_"
        for c in project_name
    )

    output_file = output_folder / f"{safe_name}_ai_input.txt"

    output_file.write_text(summary, encoding="utf-8")

    print(f"Processed: {project_name}")
    print(f"Milestone Alert: {milestone_alert}")
    print(f"Saved: {output_file}")

print("\nProject data processing completed!")
