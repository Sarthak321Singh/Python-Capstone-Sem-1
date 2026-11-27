
from datetime import datetime

from storage import load_students, load_attendance, save_attendance


# Mark attendance
def mark_attendance(student_id, date, status):

    student_id = str(student_id).strip()
    status = str(status).strip().capitalize()

    # Validate date
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except (ValueError, TypeError):
        return "Error: Date must be in YYYY-MM-DD format."

    # Validate status
    if status not in ["Present", "Absent"]:
        return "Error: Status must be Present or Absent."

    # Check whether student exists
    students = load_students()

    student_exists = any(
        student["student_id"] == student_id
        for student in students
    )

    if not student_exists:
        return "Error: Student not found."

    records = load_attendance()

    # Prevent duplicate attendance
    for record in records:
        if (
            record["student_id"] == student_id
            and record["date"] == date
        ):
            return "Error: Attendance already recorded for this date."

    # Generate attendance ID
    attendance_id = str(
        max(
            [int(record["attendance_id"]) for record in records] + [0]
        ) + 1
    )

    # Create attendance record
    new_record = {
        "attendance_id": attendance_id,
        "student_id": student_id,
        "date": date,
        "status": status
    }

    records.append(new_record)

    if save_attendance(records):
        return "Attendance marked successfully!"

    return "Error: Could not save attendance."


# Update attendance
def update_attendance(student_id, date, new_status):

    student_id = str(student_id).strip()
    new_status = str(new_status).strip().capitalize()

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except (ValueError, TypeError):
        return "Error: Invalid date format."

    if new_status not in ["Present", "Absent"]:
        return "Error: Status must be Present or Absent."

    records = load_attendance()

    for record in records:

        if (
            record["student_id"] == student_id
            and record["date"] == date
        ):
            record["status"] = new_status

            if save_attendance(records):
                return "Attendance updated successfully!"

            return "Error: Could not save changes."

    return "Error: Attendance record not found."


# Display all attendance records
def display_attendance():

    records = load_attendance()
    students = load_students()

    student_names = {
        student["student_id"]: student["name"]
        for student in students
    }

    if not records:
        print("\nNo attendance records found.")
        return

    print("\n" + "=" * 75)
    print("ATTENDANCE RECORDS")
    print("=" * 75)

    print(
        f"{'ID':<10}"
        f"{'Student ID':<15}"
        f"{'Name':<20}"
        f"{'Date':<15}"
        f"{'Status':<12}"
    )

    print("-" * 75)

    for record in records:

        name = student_names.get(
            record["student_id"],
            "Unknown"
        )

        print(
            f"{record['attendance_id']:<10}"
            f"{record['student_id']:<15}"
            f"{name:<20}"
            f"{record['date']:<15}"
            f"{record['status']:<12}"
        )

    print("=" * 75)


# Search attendance by student ID
def search_attendance(student_id):

    student_id = str(student_id).strip()

    records = load_attendance()

    results = [
        record for record in records
        if record["student_id"] == student_id
    ]

    return results


# Delete attendance record
def delete_attendance(student_id, date):

    student_id = str(student_id).strip()

    records = load_attendance()

    updated_records = [
        record for record in records
        if not (
            record["student_id"] == student_id
            and record["date"] == date
        )
    ]

    if len(records) == len(updated_records):
        return "Error: Attendance record not found."

    if save_attendance(updated_records):
        return "Attendance record deleted successfully!"

    return "Error: Could not delete attendance record."
