
from unittest import result

from storage import initialize_files
from students import (
    add_student,
    display_students,
    search_student,
    delete_student
)
from attendance import (
    mark_attendance,
    update_attendance,
    display_attendance,
    search_attendance,
    delete_attendance
)
from analytics import (
    display_student_report,
    display_overall_summary,
    get_low_attendance,
    export_attendance_summary,
    generate_all_charts
)


# Display main menu
def display_menu():
    print("\n" + "=" * 55)
    print("       ATTENDANCE MANAGEMENT AND ANALYTICS SYSTEM")
    print("=" * 55)

    print("\nSTUDENT MANAGEMENT")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Delete Student")

    print("\nATTENDANCE MANAGEMENT")
    print("5. Mark Attendance")
    print("6. Update Attendance")
    print("7. Display Attendance Records")
    print("8. Search Attendance")
    print("9. Delete Attendance")

    print("\nANALYTICS AND REPORTS")
    print("10. Individual Attendance Report")
    print("11. Overall Attendance Summary")
    print("12. Identify Low Attendance Students")
    print("13. Export Attendance Summary")
    print("14. Generate All Charts")

    print("\n0. Exit")
    print("=" * 55)


# Student management
def student_management(choice):

    if choice == "1":
        print("\n--- ADD NEW STUDENT ---")

        student_id = input("Student ID: ")
        name = input("Student Name: ")
        roll_number = input("Roll Number: ")
        course = input("Course: ")
        semester = input("Semester: ")

        result = add_student(
            student_id,
            name,
            roll_number,
            course,
            semester
        )

        print("\nRESULT:", result)

        input("\nPress Enter to continue...")

    elif choice == "2":
        display_students()
        input("\nPress Enter to continue...")

    elif choice == "3":
        keyword = input("Enter Student ID, Name or Roll Number: ")
        results = search_student(keyword)

        if results:
            for student in results:
                print(student)
        else:
            print("No matching student found.")

        input("\nPress Enter to continue...")

    elif choice == "4":
        student_id = input("Enter Student ID to delete: ")
        print(delete_student(student_id))
        input("\nPress Enter to continue...")

def attendance_management(choice):

    if choice == "5":
        print("\n--- MARK ATTENDANCE ---")

        student_id = input("Student ID: ")
        date = input("Date (YYYY-MM-DD): ")
        status = input("Status (Present/Absent): ")

        result = mark_attendance(student_id, date, status)

        print("\n" + "=" * 45)
        print("ATTENDANCE RESULT")
        print("=" * 45)
        print(result)
        print("=" * 45)

        input("\nPress Enter to return to main menu...")

    elif choice == "6":
        print("\n--- UPDATE ATTENDANCE ---")

        student_id = input("Student ID: ")
        date = input("Date (YYYY-MM-DD): ")
        status = input("New Status (Present/Absent): ")

        result = update_attendance(student_id, date, status)
        print("\n" + result)

        input("\nPress Enter to continue...")

    elif choice == "7":
        display_attendance()
        input("\nPress Enter to continue...")

    elif choice == "8":
        student_id = input("Enter Student ID: ")
        records = search_attendance(student_id)

        if records:
            print("\nAttendance Search Results:")
            for record in records:
                print(record)
        else:
            print("No attendance records found.")

        input("\nPress Enter to continue...")

    elif choice == "9":
        student_id = input("Student ID: ")
        date = input("Date (YYYY-MM-DD): ")

        result = delete_attendance(student_id, date)
        print("\n" + result)

        input("\nPress Enter to continue...")


def analytics_management(choice):

    if choice == "10":
        display_student_report()

    elif choice == "11":
        display_overall_summary()

    elif choice == "12":
        report = get_low_attendance()

        if report.empty:
            print("\nNo students below the attendance threshold.")
        else:
            print("\n--- LOW ATTENDANCE STUDENTS ---")
            print(report[
                ["student_id", "name", "attendance_percentage", "category"]
            ].to_string(index=False))

    elif choice == "13":
        export_attendance_summary()

    elif choice == "14":
        generate_all_charts()

    input("\nPress Enter to return to main menu...")

def main():

    print("\nInitializing Attendance Management System...")

    initialize_files()

    print("Application started successfully!")

    while True:

        display_menu()

        choice = input("\nEnter your choice: ").strip()

        try:
            if choice in ["1", "2", "3", "4"]:
                student_management(choice)

            elif choice in ["5", "6", "7", "8", "9"]:
                attendance_management(choice)

            elif choice in ["10", "11", "12", "13", "14"]:
                analytics_management(choice)

            elif choice == "0":
                print("\nThank you for using the system!")
                print("Application closed successfully.")
                break

            else:
                print("\nInvalid choice! Please enter a number from 0 to 14.")

        except (ValueError, KeyError, TypeError) as error:
            print(f"\nInput or data error: {error}")

        except Exception as error:
            print(f"\nUnexpected application error: {error}")


# Run application
if __name__ == "__main__":
    main()
