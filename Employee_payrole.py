#======Employee payroll Calculator======

Employee_Id = input ("Employee ID:")
Employee_Name = input ("Enter employee name:")

#basic salary

basic_salary = float(input("Enter basic salary:"))

#allowences

hra = basic_salary * .20
Dearness_allowance = basic_salary * .10
Travel_allowance = basic_salary * .12
shift_allowance = basic_salary * .15

#deductions

pf = basic_salary * .24

#gross salary

gross_salary = basic_salary + hra + Dearness_allowance + Travel_allowance + shift_allowance

#net salary

net_salary = gross_salary - pf

#salary grade 

if basic_salary >= 100000:
    category = "Team_Lead"
elif basic_salary >= 75000:
    category = "Senior_Employee"
elif basic_salary >= 45000:
    category = "Mid_Level_Employee"
else :
    category = "Junior Employee"
    

print ("Employee_Id:" ,Employee_Id)
print ("Employee_Name:" ,Employee_Name)
print ("basic_salary:" ,basic_salary)
print ("hra:",hra)
print ("Dearness_allowance:" ,Dearness_allowance)
print ("Travel_allowance:" ,Travel_allowance)
print ("shift_allowance:" , shift_allowance)
print ("pf:",pf)
print ("gross_salary:" ,gross_salary)
print ("net_salary:" ,net_salary)
print ("category:" ,category)


