# Check if a number is even or odd without using %.
# num = 45
# if num > 0:
#     if num % 2 == 0:
#         print("Positive Even")
#     else:
#         print("Positive Odd")

# 🔹 Explanation

# 17 // 2 = 8

# 8 * 2 = 16

# 16 != 17 → Odd

# If num = 18:

# 18 // 2 = 9

# 9 * 2 = 18

# 18 == 18 → Even

# 2 Find the largest of three numbers.
# num1 = 10
# num2 = 20
# num3 = 30

# if num1 > num2:
#     print("NUM1 is greater", num1)

# elif num2 > num3 and num1 < num2:
#     print("NUM2 is greater",num2)
# else:
#     print("NUM3 is greater",num3)

# gpt 
# s = str(num)
# if int(s[0]) > int(s[-1]):
#     print("First digit is greater")
# else:
#     print("Last digit is greater")



# num = int(input("Enter a random year :", ))
# if num % 4 == 0 and num % 400 == 0 :
#     print("The year is a leap year")
# elif num % 100 == 0 :
#     print("Year is not a leap year")

# num = 4321
# a = num % 10
# print(a) # 1
# b = (num // 10) % 10
# print(b) # 2
# c = ( num // 100 ) % 10
# print(c) # 3
# d = ( num // 1000) % 10
# print(d) # 4
# if d > a :
#     print("The 1st digit is greater then the last")
# else:
#     ("The Last digit is greater")


# vowels = {'a', 'e', 'i', 'o', 'u'}   # vowels

# char  = input(" Enter the Text in lower case : ").lower()

# if char in vowels:
#     print("its a vowel")
# elif char.isalpha():
#     print("its a consonent")
# else:
#     print("its not a alphabet")


##########################  Loops #############################################
# Q1. Print numbers from 1 to 10 using a loop.
# for i in range ( 1 , 11):
#     print(i)

# Q2. Print the sum of numbers from 1 to 100.
# num = 0
# for i in range (1,101):
#     if i < 101:
#         num = num + i 
#     print(num)
# Q3. Print multiplication table of a number (e.g., 5).
# num = int(input('enter your number = '))
# i = 0 
# while i < 11:
#     i+=1
#     if i < 11 :
#         num1 = num*i
#         print(f"{num} x {i} = {num1}")
#         continue
# Q4. Reverse a number using a loop.
# num = 423
# i = 0
# for i in range (1):
#     if i<1:
#         num1 = num % 10
#         num2 = (num // 10 ) % 10
#         num3 = ( num // 100 ) % 10
#         num4 = (num3, + num2, + num1)
#         print(num4)
#         i+=1
# OUTPUT :- (4, 2, 3)





# n = 5
# a = 5

# for i in range(1,n+1): # n+1 = 6 so it will print till 5.
#     for a in range(1,6):
#         if i >=5 and a<=5:
#             i = "*" * a
#         # b = "*" * 2
#         # c = "*" * 3
#         # e = "*" * 4
#         # d = "*" * 5
#         print(i)
#         a+=1
#         # print(a)
#         # print(b)
#         # print(c)
#         # print(e)
#         # print(d)
        
# gpt 
# # Number of rows in the triangle
# n = 5

# # Outer loop for rows
# for i in range(1, n+1): this are the number of rows form 1 to 5 , n+1 will return no. till 5
#     # Inner loop for printing stars in each row
#     for j in range(i): 
#         print("*", end="")   # Print star without moving to new line
#     print()  # Move to the next line after each row


# this loops in the range of i  so if i = 1 it will print 1 * ,
#  and cause of print()(This print() just moves the cursor to the next line 
# (it prints nothing, only the newline as this is the core job of print function 
# to execute the given argument and move to next line ).) will move to next itteration , 
# then as the value of i incress eg 2 so the inner loop will rune twice 
# and will print 2 * bellow one another and end="" will concatinate them together 
# like insted of printing them on different lines it will just 
# join the output on all lines , 
# then again the i's value will incress and more * will be printed
    
      
    
   




# range(1, n+1) → generates numbers starting from 1 up to n (here 5).
# So it gives: 1, 2, 3, 4, 5

# The loop runs once for each number.

# print(i) → prints that number.

# i = 0
# while i < 5:
#     print(i)
#     i += 1
# # Output: 0 1 2 3 4

######## Reverse number code ############
# num = int(input("Please enter a number: "))
# rev = 0 
# 12345
# while num>0:
#     digit = num % 10
#     rev = rev * 10 + digit
#     num = num // 10
    
# print(rev)
    

# Use a loop until number becomes 0:

# while num>0:
# digit = num % 10 , Extract the last digi
# 
# Q5. Find the factorial of a number using a loop.
# num = int(input("Enter your number : "))
# fact = 1
# for i in range (1,num+1):
#     fact = fact*i
    
# print(fact)

# using while loop
# num = int(input("Enter your number : "))
# fact = 1
# i = 1
# while i <= num:
#     fact = fact*i
#     i+=1
    
# print(fact)

# even number's
# num = 50

# for num in range(2,num+1,2):
#     print(num)

# Odd number's

# num = 50

# for num in range(1,num+1,2):
#     print(num)

# i = 0
# a=0
# for i in range(1,i+1):
#     for a in range(1,a+1):
#         i = i*a
#         i+=1
#         a+=1

# print(i)



# Q8. Print the squares of numbers from 1 to 10.
# for i in range(1,11):
#     num = i*i
#     i+=1
#     print(num)
# Q9. Print the cube of numbers from 1 to 10.
# for i in range(1,11):
#     num = i*i*i
#     i+=1
#     print(num) 
# 
#  


# Q10. Find the sum of even numbers from 1 to 100.
# num = 0
# for i in range(2,101,2):
#     num= num + i

# print(num)

# Q11. Find the sum of odd numbers from 1 to 100.
# num = 0
# for i in range(1,101,2):
#     num= num + i

# print(num)

# Q12. Count the number of digits in a given number.

# num = input("Enter you number :" )
# num = str(num)
# # print(list(num))
# num1 = len(num)
# print(f"The number is  of {num1} digit ")




# Q13. Calculate the sum of digits of a number.

# num = 123456789
# total = 0
# for num in range(num):
#     if num<10:
#         total = total  + num
        
# print(total)


#  no as inout 
# an empty identifier , a = 0
#  Then is in while till input is 0 ,
# digit = num // 10 , rev = rev * 10 + digit , 
# num = num // 10 , then prunt


# Q14. Print the reverse of a number (you already did this — repeat for practice).

# number = int(input("Enter you number :" ))
# revnum = 0
# while number>0:
#     digit = number % 10
#     revnum = revnum * 10 + digit
#     number = number // 10
    
# print(revnum)


# Q15. Check if a number is a palindrome (same forward and backward, e.g., 121).

# num = int(input("Enter you number :" ))
# rev = 0
# while num>0:
#     digit = num % 10 #1,2
#     rev = rev * 10 + digit #1,12,
#     num = num // 10   #12,1,0
# if num == rev :
#     print("Number is a palendrom")
# else:
#     print("its not a palendrom")


# Q16. Print the Fibonacci series up to n terms.

# n = 10
# first = 0
# second = 1
# print(first)
# print(second)
# for i in range(0,n):
#     next = first + second 
#     first = second
#     second = next 
#     print(next)




# In Python:

# num = 25
# sqrt_num = num ** 0.5
# print(sqrt_num)   # 5.0
# here ** 0.5 means 
# 25^0.5 , which means 25^1/2 , which in maths means
# root 25 and root 25 is 5. this is how **0.5 
# gives power.

# Q18. Check if a given number is prime.
    
# num = 19
# isPrime = True
# num2 = int(num**0.5)
# for i in range(2,num2+1): 
#     if num%i == 0:
#         isPrime = False
#         break

# if isPrime == True:
#     print("PRIME")
# else:
#     print("NOT PRIME")


# Q17. Print all prime numbers between 1 and 50.
# num = int(input("Enter Your Number  "))

# for current in range(2, num + 1):
#     isPrime = True
#     limit = int(current ** 0.5)

#     for i in range(2,limit+1): 
#         if current%i == 0:
#             isPrime = False
#             break

#     if isPrime:
#         print(current," Is Prime")
#     else:
#         print(current," Is Not Prime")


# Q19. Find the GCD (Greatest Common Divisor) of two numbers using a loop.

# a = int(input("Enter your number : "))
# b = int(input("Enter your number : "))
# small_num = 0

# gcd = 0
# if a < b:
#     small_num = a 
# else:
#     small_num = b
# for i in range(1,small_num+1):
#     if a % i == 0 and b % i == 0 :
#         gcd = i

       
# print(gcd)


# 🔎 How Your Program Works

# Input two numbers → a and b.

# Find the smaller number → because the GCD cannot be bigger than the smaller of the two.

# Loop from 1 to smaller number (inclusive).

# For each number i in that range:

# Check if both a and b are divisible by i.

# If yes → update gcd = i.

# Since the loop runs until the end, gcd will always hold the largest divisor found so far.

# Print gcd after the loop → this will be the Greatest Common Divisor.


# Q20. Print this star pattern:

# n = int(input("Enter your number : "))

# for i in range(1,n+1):
#     for j in range(i):
#         print("*",end="")
#     print

# Q23: Pyramid Star Pattern step by step.
# num = 5
# for i in range(1,num+1):
#     for j in range(num - i):
#         print(" ",end="")
#     for k in range(2*i-1):
#         print("*",end="")
#     print()

# Q24. Count vowels and consonants in a string.

# str = "Omkar Dalvi"
# vowels = ["A","a","E","e","I","i","O","o","U","u"]
# vowel_count =  0
# consonant_count = 0
# for char in str:
#    if char.isalpha():
#      if char in vowels:
#         vowel_count = vowel_count + 1
#      else:
#         consonant_count = consonant_count + 1

# print(vowel_count, consonant_count)

# Q25. Check if a number is Armstrong (e.g., 153 → 1³ + 5³ + 3³ = 153).

# num = 370 
# original = num 
# num1 = 0
 
# while num>0: 
#     lastd = num % 10 
#     cube = lastd ** 3 
#     num1 = num1 + cube   
#     num = num // 10 
 
# print(num1) 
 
# if num1 == original: 809 
#     print("Armstrong Number") 
# else: 
#     print("Not Armstrong")     
 
 
# Q24. Count vowels and consonants in a string.
# Q25. Check if a number is Armstrong (e.g., 153 → 1³ + 5³ + 3³ = 153).
# Q26. Check if a number is Strong (sum of factorial of digits = number).
# Q27. Print all factors of a number.
# Q28. Print prime factors of a number.
# Q29. Generate first N prime numbers.
# Q30. Print Floyd’s Triangle:

# num = 145
# original = num 
# total = 0
# while num > 0:
#     digit = num % 10  # Reset factorial for each digit
#     fact = 1
#     for i in range(1,digit+1):
#         fact = fact * i
#     total = total + fact 
#     num = num // 10

# if total == original:
#     print("strong Number")
# else:
#     print("Not strong Number")

# num = 12 

# for i in range (1,num+1):]
#     if num % i == 0:
#         print(i)
#     else:-
#         continue


# Q28. Print prime factors of a number.

# num = 4

# for i in range(2,num+1):
#     if num % i == 0:
#         isPrime = True
#         for j in range (2, i):
#             if i % j == 0:
#                 isPrime = False
#                 break
#         if isPrime:
#             print(i)

# Q29. Generate first N prime numbers.

# num = int(input("Enter how many prime numbers you want: "))

# count = 0      # how many primes we have found
# number = 2     # first number to check
# prime_list = []

# while count < num:
#     isPrime = True

#     # check if number is prime
#     for i in range(2, int(number ** 0.5) + 1):
#         if number % i == 0:
#             isPrime = False
#             break

#     # if prime → print and increase count
#     if isPrime:
#         prime_list.append(number)
#         count += 1

#     number += 1  # go to next number

# print("Prime number are:" , prime_list)



# Q20. Print this star pattern:

# n = int(input("Enter your number : "))

# for i in range(1,n+1):
#     for j in range(i):
#         print("*",end="")
#     print()

# Q23: Pyramid Star Pattern step by step.
# num = 5
# for i in range(1,num+1):
#     for j in range(num - i):
#         print(" ",end="")
#     for k in range(2*i-1):
#         print("*",end="")
#     print()

# n = int(input("Enter your number please : "))

# num = 1 

# for i in range(1,n+1):
#     for j in range(i):
#         print(num,end="")
#         num = num+1
#     print()

# Absolutely! Here’s a *well-structured topic list for Python practice and interview preparation*, in the sequence I recommend:

# ---

# ### *1. Basics & Core Concepts*  @Done

# 1. Variables, Identifiers, and Data Types
# 2. Type Casting / Conversion
# 3. Input / Output
# 4. Operators – Arithmetic, Comparison, Assignment, Logical, Bitwise, Membership, Identity

# ---
 
# ### *2. Conditional & Flow Control*  @Done

# 5. if, elif, else statements
# 6. Nested if statements
# 7. pass, break, continue
# 8. while loop
# 9. for loop
# 10. range() function and its variations

# ---

# ### *3. Functions*

# 11. Defining & Calling Functions
# 12. Parameters – Positional, Keyword, Default, Variable-length (*args, **kwargs)
# 13. Return Values
# 14. Recursion Basics @@@
# 15. Lambda Functions @@@

# ---

# ### *4. Data Structures* @@@

# 16. Lists – Indexing, Slicing, Methods 
# 17. List Comprehension
# 18. Tuples – Immutable, Indexing, Methods
# 19. Sets – Operations, Methods
# 20. Dictionaries – CRUD operations, Methods

# ---

# ### *5. Advanced Concepts* @@@

# 21. String Manipulation – Methods, Slicing, Formatting
# 22. File Handling – Read, Write, Append
# 23. Exception Handling – try, except, finally, raise
# 24. Modules & Libraries – import, from ... import ...
# 25. Iterators & Generators
# 26. Decorators (basic)
# 27. Scope – Local vs Global Variables

# ---

# ### *6. Object-Oriented Programming (OOP)* @Done

# 28. Classes & Objects
# 29. Constructors – __init__
# 30. Attributes & Methods
# 31. Encapsulation – Private & Protected Members
# 32. Inheritance – Single, Multiple, Multilevel
# 33. Polymorphism – Method Overloading & Overriding
# 34. Class & Static Methods

# ---

# ### *7. Number & String Patterns* @Done

# 35. Loops for Patterns – Stars, Numbers, Alphabets
# 36. Fibonacci Series
# 37. Prime Numbers
# 38. Factorials & Strong Numbers
# 39. Palindrome Numbers & Strings
# 40. Armstrong Numbers

# ---

# ### *8. Miscellaneous & Interview Tricks*

# 41. Comprehensions – List, Dictionary, Set
# 42. Boolean Logic & Short-circuit Evaluation @@@
# 43. assert statements @@@
# 44. Common Python Interview Questions & Tricks
# 45. Time Complexity Basics @@@@

# ---

# If you want, I can *start from Functions next, giving you **deep theory + solved examples + practice sets* just like we did for loops and numbers.

# Do you want me to start Functions now?

# Q5 – Practical Example

# Create a Library class:

# Class variable: library_name

# Instance variables: book_name, author

# Instance method: book_info() → prints book details

# Class method: update_library_name(new_name) → updates library name

# Static method: is_book_available(book_name, library_books) → returns True/False if book exists in the list

# Hint: Practice calling each method via class and object.


# oops 
# Order	Topic
# 1	Abstract Class & Interfaces
# 2	Operator Overloading (revision + deeper scenarios)
# 3	Composition vs Inheritance
# 4	Composition + Aggregation
# 5	MRO (Method Resolution Order) (advanced multiple inheritance logic)
# 6	Object Lifecycle / Garbage collection
# 7	Design Pattern Basics (Factory, Strategy, Singleton)



################## string manipulation ######################
# Now before we move to File Handling…
# Few practice questions (you solve later)

# Reverse a string without using reverse()

# Replace every vowel with *

# Extract domain from email → "abc123@gmail.com" → gmail.com

# Given a sentence → count how many words start with vowel

# input: "AAABBCCCCD" → output compress → "A3B2C4D1"

# When you're done → we check answers.


############ Composition #####################

# class Engine:
#     def start(self):
#         return "Engine started"

# class Car:
#     def __init__(self):
#         self.engine = Engine()   # Composition (Car HAS-A Engine)

#     def start_car(self):
#         return self.engine.start()

# c = Car()
# print(c.start_car())

# Great ✅
# I’ll give you 5 questions. Don’t solve now — just keep them for later practice.

# Practice Questions (Composition vs Aggregation) — To solve later

# Q1
# Create a Laptop class and inside it create a Battery object.
# Is this Composition or Aggregation? Why?

# Q2
# Consider: A Student object is passed into Course class constructor.
# Identify the relationship. Composition or Aggregation?

# Q3
# Make a class Car which accepts a Driver object from outside and also creates a MusicSystem object inside itself.
# Explain which one is Composition and which one is Aggregation.

# Q4 (Medium)
# Create a Library class which contains Books.
# Case 1: Books are created inside Library.
# Case 2: Books are given to Library from outside.
# Which case is aggregation and which is composition? Why?

# Q5 (High thinking)
# Hospital → Doctors, Patients, ICU, OT (Operation Theatre)
# Identify all relationships properly (which are aggregation vs which are composition).


# 🧩 Practice Set A – Iterator & Generator Fundamentals (10 Questions)
# Q1.

# Create a class Countdown (iterator) that prints numbers from 10 to 1 using __iter__() and __next__().

# Q2.

# Convert a list of names into an iterator and print each using next() manually.

# Q3.

# Build a class TableIterator that generates multiplication table of a given number (e.g., 5 → 5,10,15,…,50).

# Q4.

# Create a generator even_gen(n) that yields even numbers up to n.

# Q5.

# Create a generator square_gen(n) that yields squares of numbers from 1 to n.

# Q6.

# Write a generator char_gen(word) that yields one character at a time from the given string.

# Q7.

# Create a generator reverse_gen(word) that yields characters of a string in reverse order.

# Q8.

# Create an iterator class RangeIterator that mimics Python’s range(start, stop, step).

# Q9.

# Create a generator factorial_gen(n) that yields factorials of numbers from 1 to n.

# (Example: for n=5 → 1, 2, 6, 24, 120)

# Q10.

# Create a generator fib(n) that yields first n Fibonacci numbers.

# 🧩 Practice Set B – Advanced / Interview Style (10 Questions)
# Q1.

# Write a generator that yields infinite odd numbers (stop after printing first 15).

# Q2.

# Create a generator that reads a large file line-by-line and yields only lines that contain the word "error".

# Q3.

# Implement a generator prime_gen(n) that yields prime numbers up to n.

# Q4.

# Create a generator alternator(a, b) that alternates between elements of two lists:

# a = [1,3,5], b = [2,4,6] → 1,2,3,4,5,6

# Q5.

# Write a class ReversibleList that allows forward and backward iteration using separate iterator objects.

# Q6.

# Build a generator that yields the running sum of a list:

# [1,2,3,4] → 1,3,6,10

# Q7.

# Write a generator expression (one-line generator) that yields squares of even numbers in a list.

# Q8.

# Create an iterator CircleNumbers that loops through numbers 1-5 infinitely (1,2,3,4,5,1,2,3,4,5,...)

# Q9.

# Combine two generators (evens and odds) into one that yields numbers in sorted order.

# Q10.

# Create a decorator named track_generator (preview of next topic 😉) that prints
# "Generator started" before first yield, and "Generator finished" after completion.




############## Decorator #####################
# Awesome — here’s a 10-problem Decorators Practice Set (easy → medium → real-world).
# Each problem includes the goal, constraints, and example I/O. Try them, and when you’re ready, I’ll check or give step-by-step solutions.

# 🟢 Easy (1–3)
# Q1. Border Wrapper

# Goal: Write a decorator border that prints a line of ******** before and after the function.
# Constraint: The original function takes no arguments.
# Example:

# @border
# def hello():
#     print("Hello, Omkar!")
# # Output:
# # ********
# # Hello, Omkar!
# # ********

# Q2. Simple Logger

# Goal: Decorator logger that prints:

# function name,

# args and kwargs,

# and then the return value.
# Works for: any function (use *args, **kwargs).
# Example:

# @logger
# def add(a, b): return a + b
# add(3, 5)
# # Calling add with args=(3, 5) kwargs={}
# # Returned: 8

# Q3. Preserve Metadata

# Goal: Same as Q2, but preserve __name__ and __doc__ of the wrapped function (hint: functools.wraps).
# Check: print(add.__name__) should still be "add".

# 🟡 Medium (4–7)
# Q4. Only-Once

# Goal: Decorator only_once that allows the function to run only the first time; later calls should print "Already called" and do nothing.
# Example:

# @only_once
# def setup():
#     print("Configured.")

# setup()  # Configured.
# setup()  # Already called

# Q5. Time It

# Goal: Decorator timeit that measures execution time (in ms) and prints it after the function finishes.
# Hint: use time.time() or time.perf_counter().
# Example:

# @timeit
# def work(): 
#     sum(range(10_0000))
# # Output: work took 3.4 ms

# Q6. Retry

# Goal: Decorator with argument @retry(n) that retries a function up to n times if it raises an exception.
# Behavior: On final failure, re-raise the exception.
# Example:

# @retry(3)
# def flaky():
#     # randomly raise ValueError

# Q7. Validate Types (Lightweight)

# Goal: Decorator type_check(expected_types: tuple) that checks each positional argument’s type.
# If mismatch: raise TypeError("Invalid type").
# Example:

# @type_check((int, int))
# def add(a, b): return a + b

# add(3, 4)     # OK
# add(3, "4")   # raises TypeError

# 🔵 Real-World (8–10)
# Q8. Require Auth

# Goal: Decorator with argument @require_role(role) that allows function to run only if current_user["role"] == role.
# If not: print "Forbidden" and return None.
# Example:

# current_user = {"name": "Omkar", "role": "admin"}

# @require_role("admin")
# def delete_user(u): print("Deleted", u)

# Q9. Cache/Memoize

# Goal: Decorator memoize that caches function results based on arguments to avoid recomputation.
# Example:

# @memoize
# def fib(n): 
#     return n if n < 2 else fib(n-1)+fib(n-2)
# # fib(35) should be much faster with cache

# Q10. Pre/Post Conditions

# Goal: Two decorators:

# @pre(check_fn) → call check_fn(*args, **kwargs) before the function; if it returns False, raise ValueError.

# @post(check_fn) → call check_fn(result) after; if False, raise ValueError.
# Example use (any simple rule you like):

# def non_negative_args(*args, **kwargs): return all(a >= 0 for a in args)
# def result_is_int(result): return isinstance(result, int)

# @pre(non_negative_args)
# @post(result_is_int)
# def area_square(a): return a*a

# 🎯 Bonus Challenges (optional)

# BC1. Decorator @throttle(seconds) → if called again before seconds passed, ignore call.

# BC2. Decorator @count_calls → attach attribute .calls to function and increment on each call.

# BC3. Decorator stacking: combine @logger and @timeit and observe order of execution.

# If you want, pick any 2 from Easy + any 2 from Medium + any 1 from Real-World, paste your code, and I’ll review with line-by-line explanations.

# def logger(func):
#     def wrapper(*args, **kwargs):
#         print(f"Calling {func.__name__} with {args} {kwargs}")
#         result = func(*args, **kwargs)
#         print(f"{func.__name__} returned {result}")
#         return result
#     return wrapper

# @logger
# def add(a, b):
#     return a + b

# add(3, 5)

# A decorator in Python is basically a function that modifies another 
# function’s behavior — without changing its actual code.
# Think of it like wrapping a gift: the decorator is the wrapping paper 
# that adds something extra before or after the original function runs.


# logger is a decorator factory — it takes another function func as an 
# argument (in this case, add).

# This wrapper function is the one that will replace the original function.

############# ############### args ###############
# args , means when we define it with in * asterick , so this can take any number of 
# non keyword , (paramenter)name = omkar(attribute OR variable's value),
# so in args we do need to give attributes according to paramerts position 
# and can give many attributes or varibles value of one arg   

# Correct. The single asterisk (*) is what makes it a variable-length positional argument.
# Partially Correct. It takes any number of non-keyword arguments. The syntax name = value during a function call defines a keyword argument, which is handled by **kwargs (double asterisk), not *args.
# Incorrect. *args deals with positional arguments. Their position in the function call determines their order in the args tuple. Keyword arguments (key=value) are the ones that don't need to follow a positional order (and are handled by **kwargs).
# Correct, but a clarification on "arg" needed. You can pass many values (arguments) in a single function call, which are all collected into the single args tuple within the function.
# for args we pass attributes (values ) in tuple 

# *args (Arbitrary Positional Arguments)
# The *args syntax allows a function to accept an arbitrary number of non-keyworded (positional) arguments.
# When *args is used in a function definition, all the positional arguments passed to the function are collected into a tuple within the function.
# The name args is a convention; any valid variable name can be used after the asterisk, for example, *numbers, *items, etc.

# **kwargs (Arbitrary Keyword Arguments)
# The **kwargs syntax allows a function to accept an arbitrary number of keyworded arguments.
# When **kwargs is used in a function definition, all the keyword arguments passed to the function are collected into a dictionary within the function, where the keys are the argument names and the values are their corresponding values.
# Similar to *args, kwargs is a convention; any valid variable name can be used after the double asterisk, for example, **options, **settings, etc. 

# import threading 
# import time 
# def download_file(filename): 
#     print(f"Starting download: {filename}") 
#     time.sleep(3) 
#     print(f"Finished download: {filename}") 
# files = ["video.mp4", "music.mp3", "document.pdf"] 
# threads = [] 
# for file in files: t = threading.Thread(target=download_file, args=(file,)) 
# t.start() 
# threads.append(t) 
# for t in threads: 
#     t.join()

# print("All downloads complete ✅")
