

employee_file = open("19-employees.txt", "r")
for employee in employee_file.readlines():
    print(employee)
print(employee_file.readlines())

employee_file.close()
employee_file = open("19-employees.txt", "a")
employee_file.write("Toby - Human Resources\n")