from Student import Student

student1 = Student("Kemal Özyön", "CTIS", 3.95, False)
student2 = Student("Ayşe Yılmaz", "EE", 3.75, True)
student3 = Student("John Doe", "CS", 3.50, False)
student4 = Student("Beyza Taytan", "Gra", 3.1, False)

students = [student1, student2, student3, student4]

print(type(students[1]))
print(student1.on_honor_roll())