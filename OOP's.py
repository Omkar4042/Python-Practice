# 🌟 2️⃣ Key Concepts of OOP

# We’ll learn each in detail with examples:

# Class and Object

# Constructor (__init__)

# Encapsulation

# Abstraction

# Inheritance

# Polymorphism


# class Student:
#     college_name = "ABC College"   # ✅ class attribute (shared)

#     def __init__(self, name, age):
#         self.name = name            # ✅ instance attribute (unique)
#         self.age = age

# # creating objects
# s1 = Student("Omkar", 21)
# s2 = Student("Rahul", 22)

# print(s1.name, s1.age, s1.college_name)
# print(s2.name, s2.age, s2.college_name)


# Omkar 21 ABC College
# Rahul 22 ABC College



# class Student:
#     college_name = "ABC College"

#     def __init__(self, name):
#         self.name = name

# s1 = Student("Omkar")
# s2 = Student("Rahul")

# # changing instance variable
# s1.name = "OM"

# # changing class variable
# Student.college_name = "XYZ University"

# print(s1.name, s1.college_name)
# print(s2.name, s2.college_name)

# OM XYZ University
# Rahul XYZ University


 
# Q4 – Mixed Methods

# Create a Student class:

# Attributes: name, marks

# Instance method: show() → prints name and marks

# Class method: set_passing_marks(cls, marks) → sets class-level passing
# marks

# Static method: is_passed(marks) → returns True if marks >= passing marks

# Hint: Combine all three types, cls for class variable, self for object,
# static method for calculation.


# class student:
#     passing_marks = 35 # class variable

#     def __init__(self,name,marks):
#         self.name = name  # instance variables
#         self.marks = marks # instance variables
  
#     def show(self): # instance methods
#         print(f"Student Name:{self.name}, Marks : {self.marks}")

#     @classmethod
#     def set_passing_marks(cls,marks):
#         cls.passing_marks  = marks
#         print(f"Upadated passing marks : {cls.passing_marks}")

#     @staticmethod
#     def is_passed(marks):
#         return marks >= student.passing_marks
    
# s1 = student("Om",90)
# s2 = student("omkar",30)

# s1.show()
# s2.show() 

# student.set_passing_marks(40)

# print(student.is_passed(s1.marks))
# print(student.is_passed(s2.marks))



# Practice Set – Methods in Classes
# Q1 – Instance Method

# Create a Car class:

# Attributes: brand, model

# Instance method: display_info() → prints brand and model

# Hint: Use self to access brand and model.


# class car:
#     def __init__(self,brand,model):
#         self.brand = brand 
#         self.model = model 

#     def display_info(self):
#         print(f"Car Brand : {self.brand} and Car Model : {self.model}")
    
# a1 = car("BMW","M5")
# a1.display_info()


# Q2 – Class Method

# Create a BankAccount class:

# Class variable: bank_name = "Open Bank"

# Class method: change_bank_name(new_name) → changes bank_name

# Test: Create 2 accounts and change the bank name using class method, see effect on both accounts

# Hint: Use @classmethod and cls.

# class BankAccount:
#     bank_name = "Open Bank"

#     def __init__(self,name,Balance):
#         self.name = name 
#         self.Balance = Balance 

#     def display_info(self):
#         print(f" name : {self.name} , Balance : {self.Balance} and Bank Name : {self.bank_name}")
#         # print(f" name : {self.name} , Balance : {self.Balance} and Bank Name : {self.bank_name}")
    
#     @classmethod
#     def change_bank_name(cls,new_name):
        
#         print(f"Old Bank Name : {cls.bank_name}")
#         cls.bank_name = new_name # in between cause of order of execution check it
#         print(f"upadated Bank Name : {cls.bank_name}")

# a1 = BankAccount("Om",5000)
# a2 = BankAccount("omkar",10000)

# print("\nBefore changing bank name:")
# a1.display_info()
# a2.display_info()
# print("\nUpdating bank name...")
# BankAccount.change_bank_name("OD's Bank")
# print("\nAfter changing bank name:")
# a1.display_info()
# a2.display_info()

# Q3 – Static Method

# Create a MathUtility class:

# Static method: is_even(num) → returns True if num is even, else False

# Test: Call it using class and object both

# Hint: Use @staticmethod. No self or cls needed.

# class Mathutility:
#     def __init__(self,num):
#         self.num = num 

#     @staticmethod
#     def is_even(num):
#         return num % 2 == 0 

# # a1 = Mathutility(7)
# # a1.is_even(7)
# a2 = Mathutility(10)


# # print(a2.is_even(10)) 
# print(a2.is_even(a2.num))

# print(Mathutility.is_even(7)) , #please explain another type of calling 

       


        # if num % 2 == 0:
        #     return "Num is even"
        # else:
        #     return "Num is odd"

# Q5 – Practical Example

# Create a Library class:

# Class variable: library_name

# Instance variables: book_name, author

# Instance method: book_info() → prints book details

# Class method: update_library_name(new_name) → updates library name

# Static method: is_book_available(book_name, library_books) → returns True/False if book exists in the list

# Hint: Practice calling each method via class and object.

# class Library:
#     library_name = "Kiran Library"

#     def __init__(self, book_name , author):
#         self.book_name = book_name
#         self.author = author 

#     def book_info(self):
#         print(f"Book_name :  {self.book_name} and  author : {self.author} " )

#     @classmethod
#     def update_libarary_name(cls,new_name):
#         cls.library_name = new_name 
#         print(f"New_libarary : {cls.library_name} ")
#         print(f" old_libarary : {Library.library_name} ")

#     @staticmethod
#     def is_book_available(book_name , library_books):
#         return  book_name in library_books
    
# a1 = Library("A Monk Who Sold His Fariery","Omkar")


# a1.book_info() # object calling

# library_books = ["A Monk Who Sold His Ferrari","The Alchemist", "Ikigai"]
# Library.update_libarary_name("Omkar's Libarary")



# print(Library.is_book_available("The Alchemist",library_books))






# Method Calling
# s1.show()

# This means: “Call the show() function for the object s1.”

# Internally, Python does this:

# So the object s1 is passed as the first argument (self).

# self = s1, so it prints:
# Name: Om, Marks: 90

# @staticmethod means — this method does not take self or cls as parameters.
# It’s independent of both object and class instances.

# It’s used when the function logically belongs to the class,
# but doesn’t need to modify or access object (self) or class (cls) data directly.

# using the class name directly.
# This is fine because passing_marks is a class variable, and static methods can still access class variables if they reference the class name explicitly.
# a static method is just like a normal function,
# but it’s kept inside a class because it’s logically connected to that class.
# since your method is static, it doesn’t automatically know which object’s marks to use —
# that’s why we pass marks manually as an argument.
# In short:

# Static methods are independent functions inside a class.

# They don’t get self or cls automatically.

# You must pass whatever data they need manually — here, just marks.
# Think of it like this:

# Outside the class

# You could write a normal function like:

# def is_passed(marks):
#     return marks >= 40


# That’s exactly what your static method does —
# except it’s written inside the class for organization and relevance.
# 3. Can be called from both class and object

# You can call it like:

# Student.is_passed(80)


# or

# s1.is_passed(80)


# Both will work — since static methods don’t depend on either self or cls.

# 🎯 Benefit:
# They’re flexible to use anywhere — no dependency.
# Useful for helper or utility functions

# When you need a function that helps the class but doesn’t require access to any class data.

# Example:

# Static methods are great for helper tasks — like formatting, validating, or calculating something.



# Class method :- 
# Inheritance-friendly

# When a class method is called from a subclass,
# the cls refers to the subclass, not the parent.
# It works correctly for subclasses — keeps your code reusable and extendable.




# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

#     @staticmethod
#     def is_passed(marks):
#         return marks >= 40

# # Creating student
# s1 = Student("Omkar", 85)
# s2 = Student("Raj", 35)

# print(Student.is_passed(s1.marks))  # ✅ True
# print(Student.is_passed(s2.marks))  # ❌ False

#    Q1 – Method Overloading (Simulated) 🧩 1️⃣ Compile-Time Polymorphism

# Create a class MathTool with a method calculate() that:

# Adds two numbers if 2 arguments are passed.

# Adds all numbers if multiple are passed.

# Hint: Use *args.

# class mathtool:
#     def calculation(self,*args):
#         return sum(args)
                

# a = mathtool()
# print(a.calculation(2,4))
# print(a.calculation(2,4,10))

# output :- 
# 6
# 16


# Q2 – Method Overriding ✅ This is Runtime Polymorphism

# Create a class Shape with a method area().
# Then make subclasses Circle and Rectangle overriding area().

# Expected Output
# Circle area = 78.5
# Rectangle area = 20


# class shape:
#     def area(self):
#         return f" finding area "
    
# class circle(shape):
#     def __init__(self,radius):
#         self.radius = radius
        
#     def area(self,):
#         return 3.14*(self.radius**2)
    
# class rectangle(shape):
#     def __init__(self,length,breadth):
#         self.length = length
#         self.breadth = breadth
        
#     def area(self):
#         return self.length*self.breadth

# # a = [circle(5),rectangle(4,3)]


# for i in [rectangle(4,3),circle(5)]: # Here, shape is just a temporary reference variable (like x in a loop).

#     print(i.area())


#     Q3 – Duck Typing

# Create classes Cat and Dog both having a method speak().
# Then write a function make_sound(animal) that calls animal.speak()
# and works for both objects.

# “If it walks like a duck and quacks like a duck — it’s a duck.”
# Python doesn’t care about the type of object, only if it has the method being called.

# class cat:
#     def speak(self):
#         print("cat says Mewo")

# class dog:
#     def speak(self):
#         print("dog says bhouu")
 
# def make_sound(sounds):
#     sounds.speak()

# make_sound(cat())
# make_sound(dog())




# Q4 – Operator Overloading = compile time polimorphism

# Create a class Money with attributes rupees and paise.
# Overload the + operator so that you can add two Money objects.

# Example

# type 1 

# class Money:
#     def __init__(self,rupees,paise):
#         self.rupees = rupees
#         self.paise = paise

#     def __add__(self,other):
#         total_paise = self.paise + other.paise
#         total_rupees  = self.rupees  + other.rupees

#         if total_paise > 100:
#             total_rupees += total_paise // 100
#             total_paise = total_paise % 100

#         return Money(total_rupees,total_paise)
#     def __str__(self):
#         return f"{self.rupees} rupees and {self.paise} Paise"

# m1 = Money(10,75)
# m2 = Money(5,80)

# m3 = m1 + m2 

# print(m3)

# type2
# class Money:
#     def __init__(self, rupees, paise):
#         self.rupees = int(rupees)
#         self.paise = int(paise)
#         # normalize paise if >=100
#         if self.paise >= 100:
#             carry = self.paise // 100
#             self.rupees += carry
#             self.paise = self.paise % 100

#     def __add__(self, other):
#         if not isinstance(other, Money):
#             return NotImplemented
#         total_paise = self.paise + other.paise
#         total_rupees = self.rupees + other.rupees
#         if total_paise >= 100:
#             total_rupees += total_paise // 100
#             total_paise = total_paise % 100
#         return Money(total_rupees, total_paise)

#     def __str__(self):
#         return f"{self.rupees} rupees and {self.paise} paise"

# Output

# m1 = Money(10, 75)
# m2 = Money(5, 80)
# m3 = m1 + m2
# print(m3)   # 16 rupees and 55 paise



# Q5 – Polymorphism with Inheritance & Loop

# Create three classes:

# Teacher, Student, and Principal
# All have a method role() that prints their specific role.

# Store them in a list and loop through to call role() dynamically.

# class Teacher:
#     def role(self):
#         print("Teachers teach all subjects")

# class Student:
#     def role(self):
#         print("Student learn all subjects")

# class Principal:
#     def role(self):
#         print("Principal handels the entire school")

# for i in [Teacher(),Student(),Principal()]:
#     i.role()  


# 🧩 Level 1: Public vs Private Basics

# Q1. Create a Student class with attributes:
# name (public)
# __marks (private)
# Add methods:
# show_details() → prints both name and marks
# Try accessing __marks directly from outside — observe what happens.

# class Student:
#     def __init__(self,name, marks):
#         self.name = name
#         self.__marks = marks 
   
#     def show_details(self):
#         print(f"name = {self.name} and marks = {self.__marks}")

# s = Student("om",100)
# s.name = "omkar"
# s.__marks = 90
# s.show_details()



# 🧩 Level 2: Getter and Setter
# Q2. Modify the above Student class to include:
# A getter get_marks()
# A setter set_marks() that sets marks only if between 0–100.
# Otherwise, print “Invalid marks”.

# class Student:
#     def __init__(self,name, marks):
#         self.name = name
#         self.__marks = marks 
   
#     def show_details(self):
#         print(f"name = {self.name} and marks = {self.__marks}")

#     @property
#     def get_details(self):
#         return self.__marks
    
    
#     def set_details(self,new_marks):
#         if 0 <= new_marks <= 100:
#             self.__marks = new_marks
#         else:
#             print("Invalid Input")

# s = Student("om",100)

# s.show_details()

# print(s.get_details)

# s.set_details(98)

# print(s.get_details)

# s.show_details()






# 🧩 Level 3: Using @property Decorator
# Q3. Recreate the Student class using:
# @property for getting marks
# @marks.setter for updating marks
# Then test it with both valid and invalid inputs.

# class Student:
#     def __init__(self,name, marks):
#         self.name = name
#         self.__marks = marks 
   
#     def show_details(self):
#         print(f"name = {self.name} and marks = {self.__marks}")

#     @property
#     def new_details(self):
#         return self.__marks
    
#     @new_details.setter
#     def new_details(self,new_marks):
#         if 0 <= new_marks <= 100:
#             self.__marks = new_marks
#         else:
#              print("Invalid Input")

# s = Student("om",100)
# s.name = "omkar"
# s.__marks = 90
# s.new_details = 92

# print(s.new_details)
# s.show_details()






# 🧩 Level 4: Protected Attributes
# Q4. Create a class Employee with a protected attribute _salary.
# Create a subclass Manager that accesses _salary and prints a message like “Manager Salary: ₹<salary>”.
# Now try to access _salary outside both classes and observe behavior.
# class Employee:
#     def __init__(self,salary):
#         self._salary = salary  

# class Manager(Employee):
#     def show_salary(self):
#         print(f"Manager Salary : {self._salary}")

# # Create an instance of Manager
# a = Manager(50000)

# # Call the method
# a.show_salary()

# print(a._salary) # calling object from outside , like not mentioning the method name but as this is the protected so it works but for private it does  not work



# 🧩 Level 5: Encapsulation + Validation
# Q5. Create a class BankAccount with:
# Private attributes __account_number and __balance.
# Public methods:
# deposit(amount) → adds to balance
# withdraw(amount) → subtracts if balance is enough
# get_balance() → returns balance safely
# Demonstrate secure access — i.e., user cannot change balance directly.

# class BankAccount:
#     def __init__(self,account_number, balance):
#         self.__account_number = int(account_number)
#         self.__balance = int(balance)

#     def check_status(self):
#         print(f"Account_Number : {self.__account_number} and Balance : {self.__balance} ")

#     def deposit(self, amount):
#         if amount < 0 :
#             raise ValueError("Deposit must be positive")
#         else:
#             self.__balance += int(amount)

#     def withdraw(self,amount):
#         if amount <= 0:
#             raise ValueError("Amount must be more than zero")
#         if amount > self.__balance:
#             raise ValueError("Insufficint funds")
#         else:
#             self.__balance -= int(amount)
 
#     def get_balance(self):
#         return self.__balance

# b = BankAccount(123,500)
# b.deposit(200)
# b.withdraw(200)
# b.__balance = 200 # cannot change balance directly 


# print(b.get_balance())
# b.check_status()



# 🧩 Level 6: Encapsulation + Abstraction Combo
# Q6. Create a Car class:
# Private attribute: __engine_status
# Methods:
# start_engine() → sets __engine_status to True
# stop_engine() → sets it to False
# status() → prints engine state
# Try changing __engine_status manually and observe what happens.

# class  Car:
#     def __init__(self,engine_status = False):
        
#         self.__engine_status = engine_status

#     def start_engine(self):
#         self.__engine_status = True
#         return f"Engine Started"

#     def stop_engine(self):
#         self.__engine_status  = False
#         return f"Engine Truned OFF"

#     def status(self):
#         if self.__engine_status == True:
#             print(f"Current Engine Status is ON : {self.__engine_status}")
#         else:
#             print(f"Current Engine Status is OFF : {self.__engine_status}")

    
# c = Car()
# c.start_engine()
# c.stop_engine()
# c.status()

# c.__engine_status = True
# c.status()

# here we have set or tried to directly set engine status as true but it 
# does not  work as its a prive varible 


        



# 🧩 Level 7: Real-Life Problem
# Q7. Create a Patient class for a hospital management system:
# Private attributes: __name, __age, __medical_history
# Provide getters/setters for each, with validation:
# Age must be > 0

# Medical history must be a list of strings
# Ensure no one can modify them directly.


############# Abstraction ######################

# Quick small exercise for abstract class

# (just reply with code, no explanation needed — I want to test 
# how much you got)

# Create an abstract class Payment with abstract method pay().
# Create subclasses UPI and Card where pay() returns different messages.
# Make a list of both objects and loop + call pay().

# Example output can be:

# UPI payment successful
# Card payment successful




# from abc import ABC, abstractmethod 

# class Payment(ABC):
#     @abstractmethod
#     def pay(self):
#         pass

# class UPI(Payment):
#     def pay(self):
#         return "payment made with UPI"
    
# class Card(Payment):
#     def pay(self):
#         return "payment made with card"

# for i in [UPI(),Card()]:
#     print(i.pay())

# @dataclass
# class Money:
#     rupees: int
#     paisa: int

# m1 = Money(10,20)
# m2 = Money(10,20)

# print(m1 == m2)   # True automatically! because dataclass compares values not reference



# from dataclasses import dataclass,field 

# @dataclass (order=True)
# class Student :
    
#     marks: int
#     name: str = field(compare=False)

# a = Student(110, "OM")
# b = Student(120, "loki")
# c = Student(130, "omkar")

# topper = max([a,b,c])
# print(topper)

# here we use field in it we set the name is not comparable 
# field is a special helper function in dataclasses which is used to 
# customize how each variable behaves inside a dataclass.
# name and marks are called fields.


# from dataclasses import dataclass , field

# @dataclass
# class Product:
#     name : str
#     price : int
#     quantity : int
    
   
#     def total_cost(self):
#         return self.price*self.quantity
    
# p1 = Product("pepsi",10,100)
# p2 = Product("cococola",20,200)
# p3 = Product("amul lassi ",30,300)
    
# products = [p1,p2,p3]

# for p in products:
#     print(p.name , p.total_cost())

# pepsi 1000
# cococola 4000
# amul lassi  9000






# Q1:

# Create a file named student.txt
# Write 3 names inside it using Write Mode.

# with open("student.txt","w") as f:
#     f.write("Hellow Gpt\n")

# Q2:

# Append 2 more names into same file.

# with open("student.txt","a") as f:
#     f.write(" Yoo GPT \n")
#     f.write(" Yoo Again\n")

# Q3:

# Read the file and print each name separately by looping line by line.

# (Hint: for line in f:)

# with open("student.txt","r") as f:
#     print(f.read())

# Create file utils.py with function greet(name) → returns "Hello <name>"

# Then in second file app.py import greet and print greeting.

# Tell me when done.

######################v# ITERATORS  #v################################
# Iterator = Object which can be iterated one item at a time using next()
# nums = [10,20,30]

# it = iter(nums)   # converting list to iterator

# print(next(it))   # 10
# print(next(it))   # 20
# print(next(it))   # 30


# GENERATORS

# def mygen():
#     yield 1
#     yield 2
#     yield 3

# g = mygen()

# print(next(g))   # 1
# print(next(g))   # 2
# print(next(g))   # 3


class Counter:
    def __init__(self, limit):
        self.limit = limit
        self.start = 1

    def __iter__(self): # tell to return one at a time 
        return self

    def __next__(self):
        if self.start <= self.limit:
            value = self.start
            self.start += 1
            return value
        else:
            raise StopIteration

c = Counter(5)
for i in c:
    print(i)


1
2
3
4
5

# __iter__() → makes object iterable (required method).

# __next__() → returns next value on each next() call.

# StopIteration → tells Python loop is finished.