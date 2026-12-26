import threading
from datetime import date
import time
class Book:
    def __init__(self,bid,bname,author,fine):
        self.bid = bid
        self.bname = bname 
        self.author = author 
        self.__fine = fine
        self.issue_date = date.today()

    def get_fine(self):
        return self.__fine

    def set_fine(self,new_fine):
        if new_fine < 0:
            raise ValueError("Fine cannot be negative")
        self.__fine = new_fine

    def calculate_fine(self):
        Base_fine = 50
        Late_return = 10
        Additional = self.get_fine()
        total = Base_fine + Late_return + Additional
        return total

    def display(self):
        print("\n --Library Book Records--")
        print("\nBook ID: ",self.bid)
        print("\nBook Name: ",self.bname)
        print("\nAuthor of the book: ",self.author)
        print("\nIssue Date: ",self.issue_date)
        print("\nCurrent Fine: ",self.get_fine())
        print("\nTotal fine: ",self.calculate_fine())
class Library:
    def __init__(self):
        self.Books = []
    def add_books(self,Books):
        self.Books.append(Books)
        print("Books added successfully")

def generate_report(Books):
    print("Generating reports for : ",Books.bname)
    time.sleep(3)
    print("Generated successfully")

b1 = Book(101,"ABC","XYZ",0)
b2 = Book(102,"PQR","RST",100)
b3 = Book(103,"opq","uvw",150)

t1 = threading.Thread(target = generate_report,args=(b1, ))
t2 = threading.Thread(target=generate_report,args=(b2, ))
t3 = threading.Thread(target=generate_report,args=(b3, ))
t1.start()
t2.start()
t3.start()
t1.join ()
t2.join()
t3.join()
b1.display()
b2.display()
b3.display()
