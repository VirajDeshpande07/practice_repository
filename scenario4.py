import threading 
from datetime import date
import time 

class Bank:
    def __Account__(self,Acc_no,H_name,balance):
        self.Acc_no = Acc_no
        self.H_name = H_name
        self.balance = balance

    def get_balance(self):
        return self.balance   #getter 
    