import csv

FILENAME = "students.csv"

def add_student():
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    with open(FILENAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, marks])
    print("Student record added successfully!\n")

def view_students():
    try:
        with open(FILENAME, mode="r") as file:
            reader = csv.reader(file)
            print("\n--- Student Records ---")
            for row in reader:
                if row:  # avoid printing empty lines
                    print(f"Name: {row[0]}, Marks: {row[1]}")
    except FileNotFoundError:
        print("No records found. Please add students first.\n")

def menu():
    while True:
        print("\n1. Add Student")
        print("2. View Students")
        print("3. Exit")
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Please try again.\n")

if __name__ == "__main__":
    menu()