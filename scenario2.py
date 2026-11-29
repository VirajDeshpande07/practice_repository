# A company wants to develop an Employee Management System using Python.
#The system should store employee information, calculate performance grades, manage multiple employees in different departments,
# validate performance scores, and generate reports.

import threading
from datetime import date
import time 

# Q1. Create an Employee class with a constructor (5 Marks)
class Employee:
    def __init__(self,empid,ename,salary):
        self.empid = empid
        self.ename = ename
        self.salary = salary
        self.__performance = 0
        self.joining_date = date.today()

#Q3.Implement Getter and Setter for Performance Score
    
    def get_performance(self):      #getter method
        return self.__performance

    def set_performance(self,score):
        if score < 0 or score > 100:
            raise ValueError("Score must be between 0 and 100")
        self.__performance = score

#q4 Calculate Employee Grade using methods (5 Marks)

# Create a method calculate_grade().
    def calculate_grade(self):
        if self.__performance >=90:
            return "Excellent"
        if self.__performance >=80:
            return "Good"
        if self.__performance >=60:
            return "Average"
        else:
            return "Needs Improvement"

# Q2 Display their Employee ID, Name and Salary.
    def display(self):
        print("\n Employee Details")
        print("\n Emp name: ",self.ename)
        print("\n Empid: ",self.empid)
        print("\n Emp salary: ",self.salary)

# q10.Create a thread for report generation using sleep() and join()
    def generate_report(self):
        print("\n Generating report")
        time.sleep(3)
        print("\n Report generated Successfully")

# main program
empid = int(input("Enter Employee Id: "))
empname = input("Enter Employee Name: ")
salary = float(input("Enter Employee Salary: "))
e1 = Employee(empid,empname,salary)
e2 = Employee(empid,empname,salary)

#q6 Handle invalid performance scores using Exception Handling
try:
    score = float(input("Enter score between 0 to 100: "))
    e1.set_performance(score)
    e2.set_performance(score)
except ValueError as e:
    print("Invalid score",e)

#display details
e1.display()
e2.display()

t1 = threading.Thread(target = e1.generate_report)
t2 = threading.Thread(target = e2.generate_report)

t1.start()
t2.start()

t1.join()
t2.join()

print("Execution Complete")
