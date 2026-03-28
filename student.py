students = {}

def add_student():
    usn = input("Enter USN: ")

    if usn in students:
        print("Student already exists!\n")
        return

    name = input("Enter Name: ")

    marks = []
    print("Enter marks for 10 subjects:")
    for i in range(10):
        m = int(input(f"Subject {i+1}: "))
        marks.append(m)

    students[usn] = {
        "name": name,
        "marks": marks
    }

    print("Student added successfully!\n")


def view_student():
    usn = input("Enter USN to view result: ")

    if usn in students:
        data = students[usn]
        total = sum(data["marks"])
        avg = total / 10

        print("\n--- Student Details ---")
        print("Name:", data["name"])
        print("USN:", usn)
        print("Marks:", data["marks"])
        print("Total:", total)
        print("Average:", avg)

        if total >= 700:
            print("Grade: Excellent")
        elif total >= 500:
            print("Grade: Good")
        elif total >= 300:
            print("Grade: Satisfactory")
        else:
            print("Grade: Needs Improvement")
        print()

    else:
        print("Student not found!\n")


def display_all():
    if not students:
        print("No student records found!\n")
        return

    print("\n--- All Students ---")
    for usn, data in students.items():
        print(f"USN: {usn}, Name: {data['name']}")
    print()


def update_student():
    usn = input("Enter USN to update: ")

    if usn in students:
        name = input("Enter new name: ")

        marks = []
        print("Enter new marks for 10 subjects:")
        for i in range(10):
            m = int(input(f"Subject {i+1}: "))
            marks.append(m)

        students[usn] = {
            "name": name,
            "marks": marks
        }

        print("Student updated successfully!\n")
    else:
        print("Student not found!\n")


def delete_student():
    usn = input("Enter USN to delete: ")

    if usn in students:
        del students[usn]
        print("Student deleted successfully!\n")
    else:
        print("Student not found!\n")


# ----------- Main Menu -----------
while True:
    print("----- Student Management System -----")
    print("1. Add Student")
    print("2. View Student Result")
    print("3. Display All Students")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_student()
    elif choice == '2':
        view_student()
    elif choice == '3':
        display_all()
    elif choice == '4':
        update_student()
    elif choice == '5':
        delete_student()
    elif choice == '6':
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Try again.\n")
