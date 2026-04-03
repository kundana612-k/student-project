import os

FILE_NAME = "students.txt"

# Add Student
def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks = input("Enter marks: ")

    with open(FILE_NAME, "a") as f:
        f.write(name + "," + roll + "," + marks + "\n")

    print("✅ Student added successfully!\n")


# View Students
def view_students():
    if not os.path.exists(FILE_NAME):
        print("No records found.\n")
        return

    with open(FILE_NAME, "r") as f:
        print("\n--- Student Records ---")
        for line in f:
            name, roll, marks = line.strip().split(",")
            print(f"Name: {name}, Roll: {roll}, Marks: {marks}")
        print()


# Search Student
def search_student():
    roll_search = input("Enter roll number to search: ")
    found = False

    with open(FILE_NAME, "r") as f:
        for line in f:
            name, roll, marks = line.strip().split(",")
            if roll == roll_search:
                print(f"Found → Name: {name}, Marks: {marks}\n")
                found = True
                break

    if not found:
        print("❌ Student not found\n")


# Delete Student
def delete_student():
    roll_delete = input("Enter roll number to delete: ")
    found = False

    if not os.path.exists(FILE_NAME):
        print("No records found.\n")
        return

    with open(FILE_NAME, "r") as f:
        lines = f.readlines()

    with open(FILE_NAME, "w") as f:
        for line in lines:
            name, roll, marks = line.strip().split(",")
            if roll != roll_delete:
                f.write(line)
            else:
                found = True

    if found:
        print("🗑️ Student deleted successfully!\n")
    else:
        print("❌ Student not found\n")


# Main Menu
while True:
    print("===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Exiting program...")
        break
    else:
        print("Invalid choice\n")