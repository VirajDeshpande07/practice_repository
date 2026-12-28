import threading
from datetime import date 
import time

class Students:
    def __init__(self,sid,sname,course,):
        self.sid = sid
        self.sname = sname 
        self.course = course
        self.__marks = 0
        self.admission_date = date.today()

    def get_marks(self):
        return self.__marks

    def set_marks(self,marks):
        try:
            if marks < 0:
                raise ValueError ("Marks cannot be negative")
            self.__marks = marks
        except ValueError as e:
            print('Error:',e)

    def calculate_grade(self):
        marks = self.get_marks()

        if marks >=90:
            return "A"
        elif marks >=75:
            return "B"
        elif marks >=60:
            return "C"
        elif marks >=40:
            return "D"
        else:
            return "Fail"
        
    def display(self):
        print("\n---Students Records---")
        print("Student Id: ",self.sid)
        print('Student Name: ',self.sname)
        print("Student Course: ",self.course)
        print("Student Grade: ",self.calculate_grade())
        print("Admission Date: ",self.admission_date)

class College:
    def __init__(self):
        self.students=[]

    def add_students(self,students):
        self.students.append(students)
        print("Students added successfully")

def generate_report(stud):
    print("Generating reports...")
    time.sleep(3)
    stud.display()
    print("Reports generated successfully")

s1 = Students(101,'Viraj','mca')
s1.set_marks(85)

s2 = Students(102,'ayush','mba')
s2.set_marks(70)

s3 = Students(103,'sumit','bcom')
s3.set_marks(60)

c1 = College()
c1.add_students(s1)
c1.add_students(s2)
c1.add_students(s3)

t1 = threading.Thread(target=generate_report,args=(s1, ))
t2 = threading.Thread(target=generate_report,args=(s2, ))
t3 = threading.Thread(target = generate_report,args=(s3, ))

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

s1.display()
s2.display()
s3.display()
            
            
