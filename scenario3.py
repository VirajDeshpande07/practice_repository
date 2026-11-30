# Problem statement
# A library wants to develop a Library Management System using Python.
# The system should store book information, calculate late return fines, manage multiple books in different categories, validate book ratings, 
# and generate library reports.

import threading 
from datetime import date
import time
import fine

#q1 create a book class with constructor containing BOOKid, Book namw and author 
class Book:
    def __init__(self,bid,bname,author):
        self.bid = bid
        self.bname = bname
        self.author = author
        self.__rating = 0
        self.issue_date = date.today()
#q3 implement getter and setter method for book rating using a private variable.

    def get_rating(self):
        return self.__rating  #getter method

    def set_rating(self,rating):    #setter method
        if rating < 0 or rating > 5:
            raise ValueError("Rating must be between 0 to 5")

        self.__rating = rating

#q4 Create calculate_fine() to calculate a fine based on late return days.
    def calulate_fine(self,days):

        return fine.calculate_fine(days)

#q2 Create two book objects and display their details.

    def display(self):
        print("\n ==Books Details==")
        print("Book ID: ",self.bid)
        print("Book Name: ",self.bname)
        print("Book Author: ",self.author)
        print("Rating: ",self.__rating)
        print("Issue Date: ",self.issue_date)