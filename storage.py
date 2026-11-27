
import csv
from pathlib import Path

# Get the project directory
BASE_DIR = Path(__file__).resolve().parent

# Define data directory
DATA_DIR = BASE_DIR / "data"

# Define CSV file paths
STUDENT_FILE = DATA_DIR / "students.csv"
ATTENDANCE_FILE = DATA_DIR / "attendance.csv"


# CSV column names
STUDENT_FIELDS = [
    "student_id",
    "name",
    "roll_number",
    "course",
    "semester"
]

ATTENDANCE_FIELDS = [
    "attendance_id",
    "student_id",
    "date",
    "status"
]


# Initialize CSV files
def initialize_files():
    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)

        for file_path, fields in [
            (STUDENT_FILE, STUDENT_FIELDS),
            (ATTENDANCE_FILE, ATTENDANCE_FIELDS)
        ]:
            if not file_path.exists():
                with open(file_path, "w", newline="", encoding="utf-8") as file:
                    writer = csv.DictWriter(file, fieldnames=fields)
                    writer.writeheader()

        print("Storage system initialized successfully!")

    except OSError as error:
        print(f"Storage initialization error: {error}")


# Load records from CSV
def load_csv(file_path):
    try:
        with open(file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)

    except FileNotFoundError:
        print(f"File not found: {file_path}")
        return []

    except (OSError, csv.Error) as error:
        print(f"Error reading CSV: {error}")
        return []


# Save records to CSV
def save_csv(file_path, fields, records):
    try:
        with open(file_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=fields,
                extrasaction="ignore"
            )

            writer.writeheader()
            writer.writerows(records)

        return True

    except (OSError, csv.Error) as error:
        print(f"Error saving CSV: {error}")
        return False


# Save student records
def save_students(students):
    return save_csv(STUDENT_FILE, STUDENT_FIELDS, students)


# Load student records
def load_students():
    return load_csv(STUDENT_FILE)


# Save attendance records
def save_attendance(records):
    return save_csv(ATTENDANCE_FILE, ATTENDANCE_FIELDS, records)


# Load attendance records
def load_attendance():
    return load_csv(ATTENDANCE_FILE)
