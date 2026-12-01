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
            raise ValueError("Bill value must not be negative")
        self.__bill_amount=bill

    def display(self):
        print("\n===Patient Details===")
        print("Patient Id: ",self.p_id)
        print("Patient Name: ",self.p_name)
        print("Patient Age: ",self.age)
        print("Register Date: ",self.registration_date)
