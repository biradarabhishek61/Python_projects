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
    
    
#45


#2========

# Sales Representative Performance Analysis

# Function to calculate total sales
def calculate_total(sales):
    total = sum(sales)
    return total


# Function to calculate average sales
def calculate_average(sales):
    average = sum(sales) / len(sales)
    return average


# Function to classify employee performance
def classify_performance(sale):

    if sale >= 100000:
        return "Excellent"

    elif sale >= 50000:
        return "Good"

    elif sale >= 25000:
        return "Average"

    else:
        return "Needs Improvement"


# Function to generate sales summary
def generate_summary(names, sales):

    total = calculate_total(sales)
    average = calculate_average(sales)

    highest = max(sales)
    lowest = min(sales)

    highest_index = sales.index(highest)
    lowest_index = sales.index(lowest)

    print("\n========== SALES SUMMARY ==========")

    print("Total Sales:", total)
    print("Average Sales:", round(average, 2))

    print("Highest Performer:", names[highest_index])
    print("Highest Sales:", highest)

    print("Lowest Performer:", names[lowest_index])
    print("Lowest Sales:", lowest)


# Main Program

names = []
sales = []

n = int(input("Enter number of employees: "))

# Get employee details
for i in range(n):

    print("\nEmployee", i + 1)

    name = input("Enter employee name: ")
    sale = float(input("Enter sales amount: "))

    names.append(name)
    sales.append(sale)


# Display employee performance
print("\n========== EMPLOYEE PERFORMANCE ==========")

for i in range(n):

    performance = classify_performance(sales[i])

    print(names[i], "-", sales[i], "-", performance)


# Generate final summary
generate_summary(names, sales)
    