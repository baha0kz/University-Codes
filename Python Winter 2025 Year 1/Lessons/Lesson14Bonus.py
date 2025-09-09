# Baha Imran
# 100976804
# Exericse B Bonus

import json

class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def calculate_average(self):
        return sum(self.grades) / len(self.grades) if self.grades else 0.0

    def __str__(self):
        return f"Name: {self.name}, ID: {self.student_id}, Grades: {self.grades}, Average: {self.calculate_average():.2f}"


class GradeManager:
    FILE_NAME = "students.txt"

    @staticmethod
    def save_students(students):
        with open(GradeManager.FILE_NAME, 'w') as file:
            json.dump([student.__dict__ for student in students], file)

    @staticmethod
    def load_students():
        try:
            with open(GradeManager.FILE_NAME, 'r') as file:
                students_data = json.load(file)
                students = []
                for data in students_data:
                    student = Student(data['name'], data['student_id'])
                    student.grades = data['grades']
                    students.append(student)
                return students
        except FileNotFoundError:
            return []


# Testing the implementation
if __name__ == "__main__":
    # Creating student instances
    student1 = Student("Alice", 101)
    student1.add_grade(85.0)
    student1.add_grade(90.0)
    student1.add_grade(88.5)

    student2 = Student("Bob", 102)
    student2.add_grade(78.0)
    student2.add_grade(82.5)
    student2.add_grade(80.0)

    student3 = Student("Charlie", 103)
    student3.add_grade(92.0)
    student3.add_grade(89.5)
    student3.add_grade(94.0)

    students = [student1, student2, student3]

    # Saving students to file
    GradeManager.save_students(students)

    # Loading students from file
    loaded_students = GradeManager.load_students()

    print("Loaded Students:")
    for student in loaded_students:
        print(student)