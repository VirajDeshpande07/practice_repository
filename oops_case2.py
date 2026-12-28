import threading
from datetime import date 
import time 
class Book:
    def __init__(self,bid,bname,author):
        self.bid = bid
        self.bname = bname 
        self.author = author 
        self.__fine = 0 

    def get_fine(self):
        return self.__fine

    def set_fine(self,new_fine):
        try:
          if new_fine < 0:
            raise ValueError("Fine cannot be negative")
          else:
            self.__fine = new_fine
        except ValueError as e:
            print("Error: ",e)

    def calculate_fine(self):
        Base_fine = 50
        Late_return = 10
        additional = self.__fine
        total = Base_fine + Late_return + additional
        return total 
    
    def display(self):
        print("\n -Book records-")
        print("\nBook Id: ",self.bid)
        print("\n Book Name: ",self.bname)
        print("\n Author Name: ",self.author)
        print("\n Fine: ",self.__fine)

class Library:
    def __init__(self):
        self.Books = []
    def add_books(self,books):
        self.Books.append(books)
        print("Books added successfully")

def generate_report(self):
    print("\n Generating Records...")
    time.sleep(2)
    print("\nReports generated: ")

b1 = Book(101,"ABC","XYZ")
b1.set_fine(10)

b2 = Book(102,"PQR","RST")
b2.set_fine(50)

b3 = Book(103,"opq","uvw")
b3.set_fine(60)


t1 = threading.Thread(target=generate_report,args=(b1, ))
t2 = threading.Thread(target=generate_report,args=(b2, ))
t3 = threading.Thread(target=generate_report,args=(b3, ))

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

b1.display()
b2.display()
b3.display()
