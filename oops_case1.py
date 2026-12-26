import threading 
from datetime import date
import time 

class Patient:
    def __init__(self,pid,pname,age,bill):
        self.pid = pid
        self.pname = pname
        self.age = age
        self.__bill = bill
        self.admitdate = date.today()
    def get_bill(self):     #getter method
        return self.__bill

    def set_bill(self,new_bill):
        if new_bill < 0:
            raise ValueError("Amount cannot be negative")
        self.__bill = new_bill
    def calculate_amt(self):
        consultation = 700
        treatment = 2000
        additional = self.get_bill()
        total = consultation + treatment + additional
        return total
    def display(self):
        print("\n ---Patient Records---")
        print("\nPatient Id: ",self.pid)
        print("\nPatient name: ",self.pname)
        print("\nPatient Age: ",self.age)
        print("\nPatient Bill: ",self.get_bill())
        print("\nTotal bill: ",self.calculate_amt())
class Hospital: 
    def __init__(self):
        self.patients=[]
    def add_patients(self,patient):
        self.patients.append(patient)
        print("Patient added successfully")

def generate_report(patient):
    print("\n Generating reports for : ",patient.pname)
    time.sleep(3)
    patient.display()

# object creation 
p1 = Patient(101,"Adam",56,7000)  
p2 = Patient(102,"Eve",50,6000)  

t1 = threading.Thread(target=generate_report, args=(p1,))
t2 = threading.Thread(target=generate_report,args = (p2,))
t1.start()
t2.start()

t1.join()
t2.join()

p1.display()
p2.display()