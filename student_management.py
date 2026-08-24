class Student:
    def __init__(self, student_id, name, age, course, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def show_details(self):
        print(f"Student_id: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Course: {self.course}")
        print(f"Marks: {self.marks}")
        print(f"Grade: {self.calculate_grade()}")
        print()

    def calculate_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 40:
            return "D"
        else:
            return "F"

        

s1 = Student(101, "Siddharaj Jadhav", 21, "Bsc-IT", 78)
s2 = Student(102, "Girish Padekar", 21, "Bsc-IT", 99)
s3 = Student(103, "Manoj Bamble", 21, "Bsc-IT", 80)
s4 = Student(104, "Vaibhav Waghmare", 21, "Bsc-IT", 85)


def add_student():

    while True:
        student_id = get_integer("Enter student_id: ",101 ,200)
        exists = False
        for student in students:
            if (student_id == student.student_id):
                exists = True
                break
        if exists:
            print("Student ID already exists.")
        else:
            break
             
    name = get_string("Enter student_name: ")
    age = get_integer("Enter student_age: ",1 , 100)
    course = get_string("Enter student_course: ")
    marks = get_integer("Enter student_marks: ",0 ,100)
        
    s5 = Student(student_id, name, age, course, marks)
    students.append(s5)

students = [s1, s2, s3, s4]


def search_student():
    n = get_integer("Enter student_id: ",101 ,200)

    for student in students:
        if student.student_id == n:
            student.show_details()
            break
    else:
        print("Student not found.")


def update_student():                                          
    
    student_id = get_integer("Enter student ID: ",101 ,200)
        
    print()
    for student in students:
        if student.student_id == student_id:

            choice = get_integer("1. Name\n2. Age\n3. Course\n4. Marks\nEnter choice: ",1 ,4)
   
            if choice == 1:
                new_name = get_string("Enter updated name: ") 
                student.name = new_name

            elif choice == 2:
                new_age = get_integer("Enter updated age: ",1 ,100) 
                    
                student.age = new_age

            elif choice == 3:
                new_course = get_string("Enter updated course: ") 
                student.course = new_course

            elif choice == 4:
                new_marks = get_integer("Enter new marks: ",0 ,100)
                    
                student.marks = new_marks

            print("Student updated successfully!")
            print()
            student.show_details()
            break
    else:
        print("Student not found.")    


def delete_student():
    student_id = get_integer("Enter student ID: ",101 ,200)
    
    print()
    for student in students:
        if student.student_id == student_id:
            students.remove(student)
            print("Student removed!")
            break
    else: 
        print("Student not found.")    


def get_integer(prompt, minimum, maximum):
    while True:
        try:
            number = int(input(prompt))
            if minimum <= number <= maximum:
                return number
            else:
                print(f"Input must be between {minimum} to {maximum}.")
        except ValueError:
            print("Please enter a valid input.")


def get_string(prompt):
    while True:
        string = input(prompt).strip()
        if string:
            return string
        else:
            print("Input cannot be empty.")


def main():         
    while True:
        print("================================\n   STUDENT MANAGEMENT SYSTEM\n================================\n")
        
        choice = get_integer("1. Add student\n2. View students\n3. Search student\n4. Update student\n5. Delete student\n6. Exit\n\nEnter your choice: ",1 ,6)
            

        if choice == 1:
            add_student()

        elif choice == 2:
            for student in students:
                student.show_details()

        elif choice == 3:
            search_student()

        elif choice == 4:
            update_student()

        elif choice == 5:
            delete_student()

        elif choice == 6:
            print("Thank you for using Student Management System!")
            break

main()

