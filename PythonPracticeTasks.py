###############
# Largest number
# def find_largest(numbers):

#     largest = numbers[0]

#     for num in numbers:
#         if num > largest:
#             largest = num

#     return largest


# nums = [3, 7, 2, 9, 5]

# print(find_largest(nums))


# steps 
# make a func
# 1 st num as larges n store in a variable 
# for loop no range direct
# if i is greater then largest then replace 
# outside loop return largest 

# def largest_num(n):
#     largest = n[0]

#     for i in n:
#         if i > largest:
#             largest = i
#     return largest 
# nums = [1,3,2,5,6]
# print(largest_num(nums))


# 2

# nums = [1,3,2,5,6]
# print(max(nums))


##############
# Vowels
# def count_vowels(text):

#     vowels = "aeiou"
#     count = 0

#     for char in text:
#         if char in vowels:
#             count += 1

#     return count


# word = "programming"

# print(count_vowels(word))

# Steps 
# make a function 
# in a variable vowels store all  vowels in small letter 
# then  a count variable starting form 0 
# a for loop no range just char in given string and use .lower() for capital letters
# if char are in vowels then  count += 1 
# then return count 


# def count_vowels(letters):

#     vowels = "aeiou"
#     vowel_count = 0
#     consonent_count =  0 

#     for char in letters.lower():
#         if char in vowels :
#             vowel_count += 1
#         else :
#             consonent_count += 1 
        

#     return vowel_count , consonent_count

# words = "omkar"
# print(count_vowels(words)) 

##############################

# def separate_letters(word):

#     vowels = "aeiou"
#     vowel_list = []
#     consonant_list = []

#     for letter in word.lower():

#         if letter.isalpha():      # ignore spaces or symbols

#             if letter in vowels:
#                 vowel_list.append(letter)

#             else:
#                 consonant_list.append(letter)

#     print("Vowels:", vowel_list)
#     print("Vowel count:", len(vowel_list))

#     print("Consonants:", consonant_list)
#     print("Consonant count:", len(consonant_list))


# word = input("Enter a word: ")

# separate_letters(word)

##################################
# Prime Number

# def check_prime(n):

#     if n <= 1:
#         return "Not Prime"

#     for i in range(2, n):
#         if n % i == 0:
#             return "Not Prime"

#     return "Prime"


# print(check_prime(7))

# steps
# make a function
# if input num is less then 1 or 0 not a prime 
# then 
# for loop form 2 to num or sqrrr num 
# if num % i == 0 then not prime 
# return outside the loop as prime as if loop completes means num is prime 

# def prime_num(n):
    
#     if n <= 1 :
#         return "not prime"
    

#     for i in range(2 , n):
#         if n % i == 0:
#             return "not prime"
        
#     return "prime"

# print(prime_num(5))



# def prime_num(n) : 

#     if n <= 1:
#         return "not prime"
    
#     for i in range(2,n):
#         if n % i == 0 :
#             return "not prime"
#     return "prime"
# print(prime_num(29)) 


########################################
# Factorial using recursion

# def factorial(n):

#     if n == 0 or n == 1:   # Base case
#         return 1

#     return n * factorial(n-1)


# print(factorial(5))

# Steps 
# make a func factorial 
# make a base case if n == 0 or 1 then return 1 
# then return n * factorial (n-1) 
# then call func and print 

# recursion n * n-1 will happen till n-1 become 1 and value for n as 1 is returned as 1 
# then calculartion will happen 

# def factorial(n):

#     if n == 0 or n == 1 :
#         return 1
    
#     return n * factorial(n-1) 
# print(factorial(4))


#####################################

# duplicate numbers in list 
# def remove_duplicates(lst):

#     unique = []

#     for num in lst:
#         if num not in unique:
#             unique.append(num)

#     return unique


# numbers = [1,2,2,3,4,4]

# print(remove_duplicates(numbers))  


# Steps 
# make a function 
# an empty list 
# for loop , check nums in list 
# if the current nums in not the empty list 
# then append the current num in empty list 
# and outside loop return the list 

# def duplicate(n):

#     single = []

#     for nums in n:
#         if nums not in single:
#             single.append(nums)

#     return single

# print(duplicate([1,1,2,3,3,4,4,5]))
############################################
# 2 

# def remove_duplicate(lst):
#     return list(set(lst))

# print(remove_duplicate([22,11,33,22,11,44,44,33,55,66,6]))

# # Steps 
# make a func 
# return in it 
# in return convert given list lst to set then there only convert same to list like 1 list at outside then after it set then the given list 

###############################
# Frequence count
# def count_frequency(lst):

#     freq = {}

#     for num in lst:
#         if num in freq:
#             freq[num] += 1 
#         else:
#             freq[num] = 1
#     return freq

# numbers = [1,2,2,3,4,4,5,5,6]

# print(count_frequency(numbers))


# here if num  is not in empty dict then as dict is a key value pair so 
# we manually set value of the the perticular num as 1 so we are giving value for that perticular num which is not in empty dict freq so both key and value are been set as are giving = 1 in code 

# make a func 
# make a empty dict 
# then with for loop ittrate on given list 
# so for nums in lst 
# then if num in freq (the num allready exis) so incress its freq by += 1 
# else set as 1 

# then come out of loop and return the  empty made dict earler 
# then print 

# def freq(n):

#     emp_dic = {}

#     for nums in n:
#         if nums in emp_dic:
#             emp_dic[nums] += 1 
#         else :
#             emp_dic[nums] = 1
#     return emp_dic

# digits =  [1,1,2,3,4,5,4,4,5,5,3]

# print(freq(digits))

########################################

# def highest_student(marks):

#     top_student = None
#     highest = 0

#     for student in marks:
#         if marks[student] > highest:
#             highest = marks[student]
#             top_student = student

#     return top_student , highest


# students = {
# "A":78,
# "B":85,
# "C":92
# }

# print(highest_student(students)) 


# the loop for students in marks here students become each key one time like a , b , c in dict
# in if condition marks[students] is a key from dict marks is dict and students is key so python internally  gets  valeu for the current key and compairs it with higest varialbes value if 
# larger then value of highes is been changed  , and student is key name is been set in top_student variable   

# Steps 

# make a func 
# two variables 
# 1 with none at start 
# another with 0 
# for loop , go through data in dict so like i in n 
# if n[i] like from the dict the key if its value which python get is greater then variable with value 0 then change 
# like n[i] = that variable like higest value 
# then do same save key in variable with none like keys or student 
# here higest_rank is None in if is not needed for higest score but its needed for lowerst 
# if we set lowers = 0 then it will be the lowset so for to find lowest we use None not 0 and in if to let 1 ittration work we use is None with or so condition beome true and loop chekc's inside logic esle it will never 
# return both variable made at start 

# def higest_value(rank):
#     name = None
#     higest_rank =  None

#     for player in rank:
#         if higest_rank is None or  rank[player] > higest_rank:
#             higest_rank = rank[player]
#             name = player
        
#     return name , higest_rank 

# players = {
#     "A" : 1,
#     "B" : 2,
#     "c" : 3,
#     "D" : 4,
#     "E" : 5
# }
        
# print(higest_value(players))


# lowest 
# def lowest_value(rank):
#     lowest_rank = None
#     Name  = None 

#     for players in rank:
#         if lowest_rank is None or rank[players] < lowest_rank :
#             lowest_rank = rank[players]
#             Name = players
        
#     return lowest_rank , Name

# players = {
#     "A" : 1,
#     "B" : 2,
#     "c" : 3,
#     "D" : 4,
#     "E" : 5
# }
        
# print(lowest_value(players))

#######################################333

# in max line , students is the og dict , then we added key=student.get so this prat will become value of that key as by default max would have check only keys not its value so to get value we use the key part 
# so the students is turend in key and key= part in value for all elements and max picks the maximum one

2 

# students = {
# "A":78,
# "B":85,
# "C":92
# }

# top_student = max(students, key=students.get)

# print(top_student)


# players = {
#     "A" : 1,
#     "B" : 2,
#     "c" : 3,
#     "D" : 4,
#     "E" : 5
# }

# Lowest_player = min(players , key=players.get) 

# print(Lowest_player)

# second highest salary 





# key = ["name"  , "age" , "city"] 
# values= ["Omkar"  , "22" , "Pune"]

# # outcome = dict(zip(key, values))

# result = dict(zip(key , values))

# print(result) 

###################################
# Reverse the dictionary (swap keys and values)

# def reverse_dict(d):

#     reversed_dict = {}

#     for key in d:
#         value = d[key]
#         reversed_dict[value] = key

#     return reversed_dict


# data = {"a":1,"b":2,"c":3}

# print(reverse_dict(data))
# output : 
# {1: 'a', 2: 'b', 3: 'c'}

# here for loop going through every element like every key by default for dict 
# then in value variable we actually get the value of the current key in loop 
# then in reversed_dict as key as set the value whihc is extracted in value varialbe 
# and python then shifts the key to value's place on its own 
# if there duplicate values then 2nd one would have overwritten the 1st 

##############################################
# OOP's 
# Create a class Student with 
# name  marks 
# add method to display student info 
# method to check pass or fail
# class  student : 

#     def __init__(self, name , marks) : # constructor 
#         self.name = name # instance variables 
#         self.marks = marks

#     def display(self) : # instance method
#         print("Name", self.name)
#         print("Marks", self.marks)
    
#     def result(self): #instance method
#         if self.marks >= 35:
#             print("Passed")
#         else:
#             print("Failed")

# m1 = student("Omkar", 100) # object 

# # m1.display() # calling 
# m1.display()
# m1.result()


##########################################
# Making multiple objects and finding total 



# calculating total for average
# total = 0

# for i in student:
#     total += i.marks

# average = total / len(student) 

# print(average)

####################################################
# find one with top marks 

# class Student:

#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks


# students = [
#     Student("Omkar", 80),
#     Student("Rahul", 70),
#     Student("Sneha", 90)
# ]


# topper = students[0]

# for student in students:
#     if student.marks > topper.marks:
#         topper = student


# print("Topper:", topper.name)
# print("Marks:", topper.marks)


############################
# Task 10 — Rectangle Class
# Create class Rectangle
# Methods:
# calculate area lengyth * width
# calculate perimeter = 2 * length + widht 

# class Rectangle: 

#     def __init__(self, length , width):
#         self.length = length
#         self.width = width 

#     def calculate_area(self):
#         area = self.length * self.width
#         return area 

#     def calculate_parimeter(self):
#         perimeter = 2 * (self.length + self.width)
#         return perimeter

# r1 = Rectangle(10,5)

# print(r1.calculate_area())
# print(r1.calculate_parimeter()) 

####################################################
# Task 11 — Bank Account Class
# Create class BankAccount
# Functions:
# deposit
# withdraw
# show balance
# Example:
# Deposit: 1000
# Withdraw: 200
# Balance: 800

# class BankAccount:
    
#     def __init__(self):
#         self.balance = 0
    
#     def deposit(self,amount):
#         self.balance += amount
#         print("Deposit:",amount)
    
#     def withdraw(self,amount):
#         if amount > self.balance:
#             print("Incsufficent Balance")
#         else:
#             self.balance -= amount
#             print("withdraw:", amount)
    
#     def show_balance(self):
#         print("Balance:", self.balance)
    
# bank = BankAccount()

# bank.deposit(5000)
# bank.withdraw(500)
# bank.show_balance()

# imp making balance = 0 
# and calling need to make object and just call class name in it 
# then use methods through the object 

###################################################

# Library 

# class Library:

#     def __init__(self):
#         self.books = ["Python", "Java", "C++"]

#     def show_books(self):
#         print("Available Books:")
#         for book in self.books:
#             print(book)

#     def borrow_book(self, book):
#         if book in self.books:
#             self.books.remove(book)
#             print("You borrowed:", book)
#         else:
#             print("Book not available")

#     def return_book(self, book):
#         self.books.append(book)
#         print("Book returned:", book)


# library = Library()

# library.show_books()

# library.borrow_book("Python")

# library.show_books()

# library.return_book("Python")

# library.show_books()



# Take input and handle invalid integer input.

# try:
#     number = int(input("Enter an integer: "))
#     print(f"Success! You entered: {number}")
# except ValueError:
#     print("That's not a valid integer. Please try again.")






############################################################

# 1 Exception Handling



# Task 1

# The Goal: Write a small script that asks a user for their age.
# If the input is not a number, it should catch the ValueError and print "Please enter a valid number."
# If the age is negative (e.g., -5), raise a custom exception called NegativeAgeError.


# class NegativeAgeError(Exception):
#     pass 

# try: 
#     age = int(input("please  enter your age :  "))

#     if age < 0 :
#         raise NegativeAgeError
    
#     if age > 18 :
#         print("Congratulation's your age is valid ")
    
#     if age <= 18 :
#         print("Age must be greater then 18  ")
    
# except ValueError :
#     print("Given input is not a number")

# except NegativeAgeError:
#     print("Invalid age input  , age must be a positive number ")





# Task 2
# Write a program that handles division by zero.
# Example:
# Enter number: 10
# Enter divisor: 0
# and Handle value error 


# Output:
# Cannot divide by zero

# try: 
#     num = int(input("Please enter a number : "))
#     divisor = int(input("Please enter a divison for the above number : "))

#     calculate = int(num / divisor)
#     print(calculate)

# except ZeroDivisionError :
#     print("Divison must not be zero")

# except ValueError :
#     print("Given input must be number")



# Task 3
# Handle invalid input type.
# Example:
# Input: abc
# Output: Invalid number
 

# try : 
#     check = int(input("Please enter a number : "))
#     print("Congratulations you have given the correct input")
# except ValueError: 
#     print("The input must be a number")




# Task 4.
# Take two numbers from user and print:
# Sum
# Product
# Division

# try:
#     # 1. Take inputs
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))

#     # 2. Calculate results
#     sum_result = num1 + num2
#     prod_result = num1 * num2
    
#     # 3. Print Sum and Product
#     print(f"\nSum: {sum_result}")
#     print(f"Product: {prod_result}")

#     # 4. Handle Division specifically
#     if num2 == 0:
#         print("Division: Error (Cannot divide by zero)")
#     else:
#         div_result = num1 / num2
#         print(f"Division: {div_result}")

# except ValueError:
#     print("Error: Please enter valid numeric values.")









# Task 5.
# # Function with default argument.
# def greet(name, message="Hello"):
#     print(f"{message}, {name}!")

# # 1. Using the default
# greet("Alice")          # Output: Hello, Alice!

# # 2. Overriding the default
# greet("Bob", "Good morning")

################################################


# 12.
# Function calling another function.

# def format_name(name):
#     """Returns the name in Title Case."""
#     return name.strip().title()

# def welcome_user(user_name):
#     """Calls format_name() to clean the input before printing."""
#     clean_name = format_name(user_name)
#     print(f"Welcome to the system, {clean_name}!")

# # Execution
# welcome_user("  jAnE dOe  ") 
# # Output: Welcome to the system, Jane Doe!


#######################  OOPS  ################################
# 1 
# Inheritance example (Parent → Child)

# class Vehicle:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model

# class ElectricCar(Vehicle):
#     def __init__(self, brand, model, battery_size):
#         # Use super() to handle brand and model
#         super().__init__(brand, model)
#         self.battery_size = battery_size

#     def display_info(self):
#         print(f"This is a {self.brand} {self.model} with a {self.battery_size}kWh battery.")

# tesla = ElectricCar("Tesla", "Model 3", 75)
# tesla.display_info()

# 2 
# class Profile :
#     def __init__(self , name , email):
#         self.name = name 
#         self.email = email 
    
#     def display_info(self) :
#         print(f"user name is {self.name} and user email is {self.email}")
    
# m1 = Profile("Omkar" , "Omkar@123")

# m1.display_info()

# 3 

# class BankAccount :

#     def __init__(self) :
#         self.__balance = 1000 # private value 

#     def get_balance(self):
#         return self.__balance
    
#     def deposit(self, amount) :
#         # self.amount = amount # here no need to save amount
#         # self.__balance = self.amount + self.__balance
#         # return self.__balance

#         if amount > 0 :      # here no need to save amount
#             self.__balance += amount
#         return self.__balance
    

# b1 = BankAccount()

# print(b1.get_balance())
# print(b1.deposit(500))


# IMP :

# IN oops print a method if it returns something or the func will be carred out but output will not be shown 
# if the method does not return then no need to print it 





# File Handling

# read(): Reads the whole file at once.
# readline(): Reads just one line.
# for line in file:: The most memory-efficient way to process large files line-by-line.

# 1. Basic Concepts
# Every file operation follows three simple steps: Open, Process (Read or Write), and Close. 
# YouTube
# YouTube
#  +1
# open() function: Takes two main arguments: the filename and the mode.
# Modes:
# 'r': Read (default). Opens for reading; error if the file doesn't exist.
# 'w': Write. Creates a new file or overwrites an existing one.
# 'a': Append. Adds data to the end of an existing file.

# . Best Practices
# Always use with: It acts as a "context manager," ensuring the file closes even if your code crashes.
# Specify Encoding: When working with text, it's safer to use encoding="utf-8" to avoid errors with special characters.
# Error Handling: Use try...except FileNotFoundError to handle cases where a file might be missing.


# IMP 
# if a file name is give for write or appen and file does not exit then py will creat a new file 

# But for read it does not make a file 
# Only then we see FileNotFoundError






## Read
# with open("notes.txt" , "r") as file:
#     content = file.read()
#     print(content)

# Output : hii Omkar 123 @@@ # file content 

# read(): Reads the whole file at once.
# readline(): Reads just one line.
# for line in file:: The most memory-efficient way to process large files line-by-line.




# ###  Write 
# with open("notes.txt", "w") as file:
#     file.write("Hellow, python\n")

# Note: write() does not add new lines automatically; you must include \n yourself.
# All old file data will be delted and only new one will be added
# 14.
# Write user name into file and read it back.



## Append

# If you want to add text to an existing file without deleting its current content, use 'a': 

# with open("notes.txt" , "a") as file :
#     file.write("\nAdding this to the end ")
# Notice .
# \n for next line 





# Task 15
# Write a program to write text into a file.
# Example:
# File name: data.txt
# Text: Hello Python


# with open("notes.txt" , "a") as file:
#     file.write("\nHello Python")

# Task 16
# Read a file and count number of words.

# with open("notes.txt" ,"r") as file :
#     content =  file.read() 
#     a   = len(content.split())
#     print(a)






# 4️⃣ API Concepts (Very Important)
# Since backend companies work with APIs, know this.
# HTTP Methods
# Method
# Use
# GET
# retrieve data
# POST
# create data
# PUT
# update data
# DELETE
# delete data

# Example API
# GET /users
# POST /users
# DELETE /users/1




# 2. How to Practice (So You Don't Forget)
# If you forget the syntax, it’s because you haven't "broken" the code enough. Use the "Feynman + 3-Step" method:

# Step 1: The "Manual" Walkthrough
# Before typing a single line, grab a pen and paper. Write down the logic in Plain English.

# Example: "I need to go through every number in the list. If the number divided by 2 has a remainder of 0, I'll put it in my 'even' bucket."
# If you can't explain it in English, you can't code it in Python.

# Step 2: Build, Break, Fix
# Don't just copy a solution. Once you get a program to work:

# Break it: Change a variable name, remove a self, or delete a colon.

# Read the Error: See what Python says.

# Fix it: This teaches your brain what the syntax actually does.

# Step 3: The 24-Hour Rule
# When you solve a problem (like Inheritance), don't look at it again today. Try to code it from scratch tomorrow morning. If you get stuck, look at your notes for 10 seconds, hide them, and try again.

# 3. Visualizing the Concepts
# To help with the logic "sticking," try to visualize the structure:
