#======students_performance_calculator======#

subjects = ["Maths", "CN", "OS", "IOT", "Cloud_computing"]

students = {
    "Tony": [92, 88, 95, 97, 91],
    "Scott": [76, 81, 69, 85, 88],
    "James": [35, 72, 66, 70, 66],
    "Brock": [55, 48, 62, 58, 80],
    "Eddie": [60, 55, 31, 34, 40]
}

for name, marks in students.items():

    total = sum(marks)
    average = total / len(marks)
    
#functions to classify grades

    if marks[0] < 36 or marks[1] < 36 or marks[2] < 36 or marks[3] < 36 or marks[4] < 36:
        grade = "F"
    elif average >= 90:
        grade = "O"
    elif average >= 80:
        grade = "A+"
    elif average >= 70:
        grade = "A"
    elif average >= 60:
        grade = "B"
    else:
        grade = "C"

    result = "FAIL" if grade == "F" else "PASS"

    print("\nName:", name)
    print("Maths:", marks[0])
    print("CN:", marks[1])
    print("OS:", marks[2])
    print("IOT:", marks[3])
    print("Cloud_computing:", marks[4])
    print("Total:", total)
    print("Average:", average)
    print("Grade:", grade)
    print("Result:", result)
    print("----------------------")

    
