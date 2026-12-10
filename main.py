class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Grade: {self.grade}")


class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self):
        name = input("Enter student name: ")
        age = input("Enter student age: ")
        grade = input("Enter student grade: ")

        student = Student(name, age, grade)
        self.students.append(student)

        print("Student added successfully!")

    def display_students(self):
        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            student.display_info()
            print("--------------------")

    def search_student(self):
        name = input("Enter student name: ")

        for student in self.students:
            if student.name.lower() == name.lower():
                student.display_info()
                return

        print("Student not found.")

    def delete_student(self):
        name = input("Enter student name: ")

        for student in self.students:
            if student.name.lower() == name.lower():
                self.students.remove(student)
                print("Student deleted successfully!")
                return

        print("Student not found.")


def main():
    manager = StudentManager()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add student")
        print("2. Display students")
        print("3. Search student")
        print("4. Delete student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            manager.add_student()
        elif choice == "2":
            manager.display_students()
        elif choice == "3":
            manager.search_student()
        elif choice == "4":
            manager.delete_student()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()