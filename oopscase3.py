'''Case Study: Employee Payroll Management System
A company wants to manage employee records, calculate monthly salaries, validate salary inputs, and generate employee payroll reports using multithreading.
1. Class: Employee
Attributes:
- Employee ID (eid)
- Employee Name (ename)
- Department (department)
- Basic Salary (private attribute __salary)
- Joining Date (joining_date)'''
import threading
from datetime import date
import time
class Employee:
    def __init__(self,Eid,Ename,Dept):
        self.Eid = Eid
        self.Ename = Ename
        self.Dept = Dept
        self.joining_date = date.today()
        self.__basic_sal = 0

    def get_sal(self):
        return self.__basic_sal

    def set_sal(self,sal):
        try:
            if sal < 0:
                raise ValueError("Salary cannot be negative")
            else:
                self.__basic_sal = sal
        except ValueError as e:
            print("Error: ",e)


    def calculate_salary(self):
        basic_sal = self.__basic_sal
        hra = basic_sal * 20 / 100
        da = basic_sal * 10 / 100
        pf = basic_sal * 5 / 100
        net_sal = basic_sal + hra + da - pf

        return net_sal
    
    def display(self):
            print("\n ---Employee Records---")
            print("\n Employee Id: ",self.Eid)
            print("\n Employee Name: ",self.Ename)
            print("\n Employee Department: ",self.Dept)
            print("\n Emp joining date: ",self.joining_date)
            print("\n Employee Salary: ",self.__basic_sal)

class Company:
    def __init__(self):
        self.Employees = []
        
    def add_emp(self,emp):
        self.Employees.append(emp)
        print("Employees added successfully")

def generate_report(emp):
    print("Generating report ... ")
    time.sleep(2)
    emp.display()
    print('Reports generated successfully')

e1 = Employee(101,'Ayush','Tech')
e1.set_sal(10000)

e2 = Employee(102,'Viraj','Dev')
e2.set_sal(200000)

e3 = Employee(103,'Sumit','HR')
e3.set_sal(5000)


c1 = Company()

c1.add_emp(e1)
c1.add_emp(e2)
c1.add_emp(e3)


t1 = threading.Thread(target=generate_report,args=(e1, ))


t2 = threading.Thread(target=generate_report,args=(e2, ))


t3 = threading.Thread(target=generate_report,args=(e3, ))

t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()

e1.display()
e2.display()
e3.display()