import threading 
from datetime import date
import time 
class Account:
    def __init__(self,acc_no,acc_type,balance):
        self.acc_no = acc_no
        self.acc_type = acc_type
        self.__balance = balance
        self.opening_date = date.today()

    def get_balance(self):
        return self.__balance

    def set_balance(self,up_bal):
        if up_bal < 0:
            raise ValueError("Balance cannot be negative")
        self.__balance = up_bal

    def deposit(self,amt):
        if amt < 0:
            raise ValueError("Deposit value should be greater than 0")
        self.__balance = self.__balance + amt
        print("Amount deposited successfully")
        print("Total Bal: ",self.__balance)

    def withdraw(self,amt):
        if amt < 0:
            raise ValueError("Withdrawal amount should be more than 0")
        self.__balance = self.__balance - amt
        print("Amount withdrawal successful")
        print("Total Balance: ",self.__balance)

    def calculate_interest(self):
        if self.acc_type == "Savings":
            rate = 5
        elif self.acc_type == "Current":
            rate = 2
        else:
            raise ValueError("Invalid Account Type")
        interest = (self.get_balance()) * rate / 100
        return interest
    
    def display(self):
        print("\n--Bank Records--")
        print("\nAccount Number: ",self.acc_no)
        print("\nAccount Type: ",self.acc_type)
        print("\nBalance: ",self.get_balance())
        print("\nAccount Opening Date: ",self.opening_date)

class Bank:
    def __init__(self):
        self.Accounts = []
    def add_account(self,account):
        self.Accounts.append(account)
        print("Accounts added successfully")

def generate_report(Accounts):
        print("Generating Reports for Account Number: ",Accounts.acc_no)
        time.sleep(3)
        print("Reports Generated Successfully")

A1 = Account(1010101,"Savings",10000)
A2 = Account(1010102,"Current",12000)

t1 = threading.Thread(target=generate_report,args=(A1, ))
t2 = threading.Thread(target=generate_report,args=(A2, ))
t1.start()
t2.start()
t1.join()
t2.join()
A1.display()
A2.display()
