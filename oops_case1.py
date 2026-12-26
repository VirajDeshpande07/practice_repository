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
# object creation 
p1 = Patient(101,"Adam",56,7000)
print("Total bill: ",p1.calculate_amt())
