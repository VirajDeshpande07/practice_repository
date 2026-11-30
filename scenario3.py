# Problem statement
# A library wants to develop a Library Management System using Python.
# The system should store book information, calculate late return fines, manage multiple books in different categories, validate book ratings, 
# and generate library reports.

import threading 
from datetime import date
import time

#q1 create a book class with constructor containing BOOKid, Book namw and author 
class Book:
    def __init__(self,bid,bname,author):
        self.bid = bid
        self.bname = bname
        self.author = author
        self.__rating = 0
#q3 implement getter and setter method for book rating using a private variable.

    def get_rating(self):
        return self.__rating  #getter method