
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from storage import STUDENT_FILE, ATTENDANCE_FILE


# Project report directory
BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)


# Attendance threshold
ATTENDANCE_THRESHOLD = 75


# Load CSV data using Pandas
def load_data():

    students = pd.read_csv(STUDENT_FILE, dtype=str)
    attendance = pd.read_csv(ATTENDANCE_FILE, dtype=str)

    return students, attendance


# Calculate attendance category
def get_category(percentage):

    if pd.isna(percentage):
        return "N/A"

    if percentage >= 90:
        return "Excellent"
    elif percentage >= 75:
        return "Good"
    elif percentage >= 60:
        return "Warning"
    else:
        return "Critical"


# Generate individual attendance report
def calculate_student_attendance():

    students, attendance = load_data()

    if students.empty:
        print("No student records available.")
        return pd.DataFrame()

    if attendance.empty:
        students["total_classes"] = 0
        students["present"] = 0
        students["absent"] = 0
        students["attendance_percentage"] = float("nan")
    else:
        attendance["status"] = (
            attendance["status"].str.strip().str.capitalize()
        )

        summary = attendance.groupby("student_id").agg(
            total_classes=("attendance_id", "count"),
            present=("status", lambda x: (x == "Present").sum()),
            absent=("status", lambda x: (x == "Absent").sum())
        ).reset_index()

        students = students.merge(
            summary,
            on="student_id",
            how="left"
        )

        students["total_classes"] = (
            students["total_classes"].fillna(0).astype(int)
        )

        students["present"] = (
            students["present"].fillna(0).astype(int)
        )

        students["absent"] = (
            students["absent"].fillna(0).astype(int)
        )

        students["attendance_percentage"] = (
            students["present"]
            .div(students["total_classes"].replace(0, float("nan")))
            * 100
        )

    students["category"] = (
        students["attendance_percentage"].apply(get_category)
    )

    return students


# Display overall attendance summary
def display_overall_summary():

    students, attendance = load_data()

    total_students = len(students)
    total_classes = len(attendance)

    if total_classes == 0:
        print("\nNo attendance records available.")
        return

    attendance["status"] = (
        attendance["status"].str.strip().str.capitalize()
    )

    present = (attendance["status"] == "Present").sum()
    absent = (attendance["status"] == "Absent").sum()

    percentage = (present / total_classes) * 100

    print("\n========== OVERALL ATTENDANCE SUMMARY ==========")
    print(f"Total Students: {total_students}")
    print(f"Total Attendance Records: {total_classes}")
    print(f"Present Records: {present}")
    print(f"Absent Records: {absent}")
    print(f"Overall Attendance: {percentage:.2f}%")
    print("================================================")


# Identify students below attendance threshold
def get_low_attendance():

    report = calculate_student_attendance()

    if report.empty:
        return report

    low_attendance = report[
        report["attendance_percentage"] < ATTENDANCE_THRESHOLD
    ]

    return low_attendance


# Display individual attendance report
def display_student_report():

    report = calculate_student_attendance()

    if report.empty:
        return

    columns = [
        "student_id",
        "name",
        "total_classes",
        "present",
        "absent",
        "attendance_percentage",
        "category"
    ]

    print("\n========== STUDENT ATTENDANCE REPORT ==========")

    print(
        report[columns].to_string(
            index=False,
            formatters={
                "attendance_percentage": (
                    lambda value: (
                        "N/A" if pd.isna(value)
                        else f"{value:.2f}%"
                    )
                )
            }
        )
    )


# Export attendance summary to CSV
def export_attendance_summary():

    report = calculate_student_attendance()

    if report.empty:
        print("No report available to export.")
        return False

    output_file = REPORT_DIR / "attendance_summary.csv"

    report.to_csv(output_file, index=False)

    print(f"Summary exported to: {output_file}")
    return True


# Generate student-wise attendance chart
def student_attendance_chart():

    report = calculate_student_attendance()

    if report.empty:
        print("No data available for chart.")
        return

    valid = report.dropna(subset=["attendance_percentage"])

    if valid.empty:
        print("No attendance percentages available.")
        return

    plt.figure(figsize=(10, 6))

    plt.bar(
        valid["name"],
        valid["attendance_percentage"]
    )

    plt.axhline(
        y=ATTENDANCE_THRESHOLD,
        linestyle="--",
        label="75% Minimum"
    )

    plt.title("Student-wise Attendance Percentage")
    plt.xlabel("Students")
    plt.ylabel("Attendance Percentage (%)")
    plt.xticks(rotation=45, ha="right")
    plt.legend()
    plt.tight_layout()

    plt.savefig(REPORT_DIR / "student_attendance.png")
    plt.close()


# Generate daily attendance trend chart
def daily_attendance_chart():

    _, attendance = load_data()

    if attendance.empty:
        print("No attendance data available.")
        return

    attendance["date"] = pd.to_datetime(
        attendance["date"],
        errors="coerce"
    )

    attendance["status"] = (
        attendance["status"].str.strip().str.capitalize()
    )

    attendance = attendance.dropna(subset=["date"])

    daily = attendance.groupby("date").agg(
        total=("attendance_id", "count"),
        present=("status", lambda x: (x == "Present").sum())
    ).reset_index()

    daily["percentage"] = (
        daily["present"] / daily["total"] * 100
    )

    plt.figure(figsize=(10, 6))

    plt.plot(
        daily["date"],
        daily["percentage"],
        marker="o"
    )

    plt.title("Daily Attendance Trend")
    plt.xlabel("Date")
    plt.ylabel("Attendance Percentage (%)")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(REPORT_DIR / "daily_attendance_trend.png")
    plt.close()


# Generate present vs absent pie chart
def attendance_distribution_chart():

    _, attendance = load_data()

    if attendance.empty:
        print("No attendance data available.")
        return

    counts = (
        attendance["status"]
        .str.strip()
        .str.capitalize()
        .value_counts()
        .reindex(["Present", "Absent"], fill_value=0)
    )

    if counts.sum() == 0:
        print("No valid attendance statuses available.")
        return

    plt.figure(figsize=(7, 7))

    plt.pie(
        counts,
        labels=counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Present vs Absent Distribution")
    plt.tight_layout()

    plt.savefig(REPORT_DIR / "attendance_distribution.png")
    plt.close()


# Generate attendance category chart
def attendance_category_chart():

    report = calculate_student_attendance()

    if report.empty:
        print("No student data available.")
        return

    counts = (
        report["category"]
        .value_counts()
        .reindex(
            ["Excellent", "Good", "Warning", "Critical"],
            fill_value=0
        )
    )

    plt.figure(figsize=(9, 6))

    plt.bar(counts.index, counts.values)

    plt.title("Student Attendance Categories")
    plt.xlabel("Category")
    plt.ylabel("Number of Students")
    plt.tight_layout()

    plt.savefig(REPORT_DIR / "attendance_categories.png")
    plt.close()


# Generate all charts
def generate_all_charts():

    student_attendance_chart()
    daily_attendance_chart()
    attendance_distribution_chart()
    attendance_category_chart()

    print("\nChart generation process completed.")
    print(f"Check the reports folder: {REPORT_DIR}")
