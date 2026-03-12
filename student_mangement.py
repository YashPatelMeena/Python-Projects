def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    course = input("Enter Course: ")
    marks = input("Enter Marks: ")

    f = open("students.txt", "a")
    f.write(roll + "|" + name + "|" + course + "|" + marks + "\n")
    f.close()
    print("Student added!")

def view_students():
    try:
        f = open("students.txt", "r")
        print("\n--- All Students ---")
        for line in f:
            data = line.strip().split("|")
            print("Roll:", data[0], "Name:", data[1], "Course:", data[2], "Marks:", data[3])
        f.close()
    except:
        print(" No records found.")

def search_student():
    roll = input("Enter Roll Number to search: ")
    found = False

    try:
        f = open("students.txt", "r")
        for line in f:
            data = line.strip().split("|")
            if data[0] == roll:
                print("\n Student Found:")
                print("Name:", data[1], "Course:", data[2], "Marks:", data[3])
                found = True
                break
        f.close()
        if not found:
            print("Student not found.")
    except:
        print("No records found.")

def delete_student():
    roll = input("Enter Roll Number to delete: ")
    try:
        f = open("students.txt", "r")
        lines = f.readlines()
        f.close()

        f = open("students.txt", "w")
        deleted = False
        for line in lines:
            if line.startswith(roll + "|"):
                deleted = True
            else:
                f.write(line)
        f.close()

        if deleted:
            print("Student deleted.")
        else:
            print("Student not found.")
    except:
        print("No records found.")

def main():
    while True:
        print("\n--- Menu ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Choose (1-5): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid choice.")

main()