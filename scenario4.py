import threading 
from datetime import date
import time 

class Bank:
    def __init__(self,Acc_no,H_name,balance):
        self.Acc_no = Acc_no
        self.H_name = H_name
        self.__balance = balance

        #stores opening date of account
        self.date = date(2024,5,10)
        print("Account Age: ",(date.today() - self.date).days,"days")

    def get_balance(self):
        return self.__balance   #getter 

    def set_balance(self,balance):
        self.__balance = balance

    def deposit(self,amount):
        if amount < 0:
            raise ValueError("Invalid deposit amount")
            self.__balance += amount

    def withdrawal(self,amount):
        if amount <= 0:
            raise ValueError("Invalid withdrawal amount")
            self.__balance -= amount

    
    #Q2 object creation
Acc_No = int(input('Enter Account Number: '))
H_name = input("Enter holders name: ")
Balance = float(input('Enter bank balance: '))

b1 = Bank(Acc_No,H_name,Balance)
amount = float(input("enter amount: "))
try:
    b1.deposit(amount)
except ValueError as e:
    print(e)    

try:
    b1.deposit(amount)
except ValueError as e:
    print(e)

try:
    b1.withdrawal(amount)
except ValueError as e:
    print(e)




