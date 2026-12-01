import threading 
from datetime import date
import time

# Create a Patient class with the following data members:
class Patient:
    def __init__(self,p_id,p_name,age):
        self.p_id = p_id
        self.p_name = p_name
        self.age = age
        self.__bill_amount = 0
        self.registration_date = date.today()

    #implement getter method
    def get_bill(self):
        return self.__bill_amount

    #implement setter method

    def set_bill(self,bill):
        if bill < 0:
            raise ValueError("Bill value cannot not be negative")
        self.__bill_amount=bill

    def display(self):
        print("\n===Patient Details===")
        print("Patient Id: ",self.p_id)
        print("Patient Name: ",self.p_name)
        print("Patient Age: ",self.age)
        print("Register Date: ",self.registration_date)
        print("Bill Amount: ",self.__bill_amount)

    # multi threading function

def generate_report(patient):
        print("\n Generating report")
        time.sleep(3)
        patient.display()

    #exception handling 
try:
        p1 = Patient(101,"Viraj",23)
        p2 = Patient(102,"Ayush",24)

        p1.display()
        p2.display()

        #update bill using setter
        bill = float(input("Update bill amount for ayush: "))
        p2.set_bill(bill)

        print("Updated bill for ayush: ",p2.get_bill())
except ValueError as e:
     print("Error: ",e)

    # multithreading 
t1 = threading.Thread(target=generate_report, args=(p1,))
t2 = threading.Thread(target = generate_report, args=(p2,))

t1.start()
t1.join()

t2.start()
t2.join()

print('Execution Complete')

