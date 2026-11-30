
from datetime import date

class Bank:
    def __init__(self, Acc_no, H_name, balance):
        self.Acc_no = Acc_no
        self.H_name = H_name
        self.__balance = balance

        self.date = date(2024, 5, 10)
        print("Account Age:", (date.today() - self.date).days, "days")

    def get_balance(self):
        return self.__balance

    def set_balance(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Invalid deposit amount")
        self.__balance += amount

    def withdrawal(self, amount):
        if amount <= 0:
            raise ValueError("Invalid withdrawal amount")
        if amount > self.__balance:
            raise ValueError("Insufficient balance")
        self.__balance -= amount

    def display(self):
        print("Account No:", self.Acc_no)
        print("Holders Name:", self.H_name)


Acc_No = int(input("Enter Account Number: "))
H_name = input("Enter holders name: ")
Balance = float(input("Enter bank balance: "))

b1 = Bank(Acc_No, H_name, Balance)



try:
    b1.deposit(5000)
except ValueError as e:
    print(e)

try:
    b1.withdrawal(3000)
except ValueError as e:
    print(e)

print("\n==Details==")
b1.display()

b1.deposit(5000)
print("After deposit:", b1.get_balance())

b1.withdrawal(3000)
print("After withdrawal:", b1.get_balance())
