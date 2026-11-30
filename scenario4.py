import threading 
from datetime import date
import time 

class Bank:
    def __init__(self,Acc_no,H_name,balance):
        self.Acc_no = Acc_no
        self.H_name = H_name
        self.__balance = balance

    def get_balance(self):
        return self.__balance   #getter 

    def set_balance(self,balance):
        self.__balance = balance

    def deposit(self,amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully")

        else:
            ("Amount is not enough")

    def withdrawal(self,amount):
        if amount <= 0:
            print("Amount should be greater than 0")

        elif amount <= self.__balance:
            self.__balance -= amount
            print("Amount withdrawed")

        else:
            ("Insuffucient balance")


    #Q2 object creation
Acc_No = int(input('Enter Account Number: '))
H_name = input("Enter holders name: ")
Balance = float(input('Enter bank balance'))

b1 = Bank(Acc_No,H_name,Balance)

#initial balance
print("Initial balance: ",b1.get_balance())

#deposit
b1.deposit(3000)
print("Total:",b1.get_balance())

#withdrawal
b1.withdrawal(2000)
print("After withdraw: ",b1.get_balance())

