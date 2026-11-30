import threading
from datetime import date
import time
import fine


# Q1. Create a Book class with constructor

class Book:

    def __init__(self,bookid,bname,author):

        self.bookid = bookid
        self.bname = bname
        self.author = author
        self.__rating = 0
        self.issue_date = date.today()


    # Q3. Getter and Setter methods

    def get_rating(self):
        return self.__rating

    def set_rating(self,rating):

        if rating < 0 or rating > 5:
            raise ValueError("Rating must be between 0 and 5")

        self.__rating = rating


    # Q4. Calculate late return fine

    def calculate_fine(self,days):

        return fine.calculate_fine(days)


    # Q2. Display book details

    def display(self):

        print("\n===== Book Details =====")

        print("Book ID:",self.bookid)
        print("Book Name:",self.bname)
        print("Author:",self.author)
        print("Rating:",self.get_rating())
        print("Issue Date:",self.issue_date.strftime("%d-%m-%Y"))


    # Q10. Thread function for report generation

    def generate_report(self):

        print("\nGenerating library report...")

        time.sleep(3)

        print("\nLibrary report generated successfully.")


# Q9. Inheritance and method overriding

class PremiumBook(Book):

    def calculate_fine(self,days):

        original_fine = super().calculate_fine(days)

        discounted_fine = original_fine * 0.90

        return discounted_fine


# Q5. Category container class

class Category:

    def __init__(self,category_name):

        self.category_name = category_name
        self.books = []


    def add_book(self,book):

        self.books.append(book)


    def display_books(self):

        print("\n===== Category Details =====")

        print("Category:",self.category_name)

        for book in self.books:

            book.display()


# Main program

print("\n===== Library Management System =====")

category_name = input("Enter Book Category: ")

c1 = Category(category_name)

n = int(input("Enter number of books: "))


for i in range(n):

    print("\nEnter Book Details")

    bookid = int(input("Enter Book ID: "))
    bname = input("Enter Book Name: ")
    author = input("Enter Author Name: ")

    choice = input("Is this a Premium Book? (yes/no): ")

    if choice.lower() == "yes":

        b1 = PremiumBook(bookid,bname,author)

    else:

        b1 = Book(bookid,bname,author)


    # Q6. Exception handling

    try:

        rating = float(input("Enter Book Rating (0-5): "))

        b1.set_rating(rating)

    except ValueError as e:

        print("Invalid Rating:",e)

        b1.set_rating(0)


    c1.add_book(b1)


# Display all books

c1.display_books()


# Calculate late fine

days = int(input("\nEnter late return days: "))

for book in c1.books:

    print("\nBook:",book.bname)

    print("Late Fine:",book.calculate_fine(days))


# Create and start thread

t1 = threading.Thread(target=book.generate_report)

t1.start()

t1.join()

print("\nExecution Complete")