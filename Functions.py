
# Q1. Write a function greet_user(name) that takes a user’s name and prints:
# def greet_user(name):
#     print(f"Hello,{name}")
# greet_user("Omkar")


# Q2. Write a function multiply(a, b) that takes two numbers and returns their product. Test it with numbers 7 and 5.
# def multiply(a,b):
#     return a*b
# mult = multiply(7,5)
# print(mult)

# Q3. Write a function is_even(num) that returns True if a number is even, False otherwise. Test it with 12 and 15.


# def is_even(num):
#     if num % 2 == 0:
#         return True
#     else:
#         return False

# even = is_even(12)
# print(even)

# Q4. Write a function sum_all(*args) that returns the sum of any number 
# of arguments. Test it with numbers 1, 2, 3, 4, 5.

# def sum_all(*args):
#     total = 0
#     for num in args:
#         total+= num
#     return total

# print(sum_all(1,2,3,4,5))

# Q5. Write a function student_info(**kwargs) that prints all details 
# of a student (like name, age, grade) using keyword arguments.
# def print_info(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key} : {value}")

# print_info(name="Rahul", age=21)

# def student_info(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key} : {value} ")
    
# student_info(name="Omkar", age="29",grade="A")

# Q6. Write a function circle_area(radius) that calculates the area of a 
# circle and returns it. Use π = 3.14.

# area = pi X r^2
# def circle_area(radius):
#     return 3.14*radius*radius 
# rad = circle_area(4)
# print(rad)

# Q7. Write a function largest_of_three(a, b, c) that returns the largest 
# of three numbers.

# def largest_of_three(a,b,c):
#     if a > b and a > c :
#         return ("{a} is the Bigger Number")
#     if b > c and b > a :
#         return ("{b} is the Bigger Number")
#     else:
#         return ("{c} is the Bigger Number")

# num = largest_of_three(4,5,3)
# print(num)


# Q8. Write a function factorial(n) that returns the factorial of a 
# number using a loop. Test with n = 6.


# def factorial(n):
#     fact = 1
#     for i in range(1,n+1):
      
#         fact = fact*i
#     return fact
    
# facts = factorial(5) 
# print(facts)

# Q9. Write a function fibonacci(n) that prints the first n terms of the 
 # Fibonacci series. Test with n = 7.

# def fibonacci(n):
#     a = 0
#     print(a)
#     b = 1
#     print(b)
#     
#     for i in range(2,n):
#         c =  a + b
#         print(c)
#         a = b
#         b = c
# fibo = fibonacci(5)
# print(fibo)

# Q10. Write a function power(base, exp=2) that raises a number to a power.
# Default should be square. Test with base = 5 and exp = 3, then with 
# base = 4 only.

# def power(base, exp=2):
#     result = base**exp
#     return result
# res = power(5,3)
# res1 = power(4)
# print(res)
# print(res1)


# Q1  Write a function is_prime(num) that returns True if the number is prime,
#  otherwise False.

# def is_Prime(num):
#     num2  = int(num**0.5)
#     for i in range(2,num2+1):
#         if num % i ==0:
#             return "Not Prime"
#     return "Prime"
# n = is_Prime(18)
# print(n)

# Here i first had used the return prime in else block in loop an it was 
# not correct so just took the return prime out side the loop as is num is not 
# getting divided by i then it will not return not prime it will come out of 
# loop and return Prime

# Q2 Write a function sum_of_digits(num) that returns the sum of all digits of a number.
# Example → 123 → 1 + 2 + 3 = 6

# def sum_of_digits(num):
#     n = 0
#     while num > 0:
#         digit = num % 10
#         n = n + digit
#         num = num // 10
#     return n 
# a = sum_of_digits(1234)
# print(a)

# Q 3 Write a function reverse_number(num) that returns the reversed form of 
# the number.
# Example → 456 → 654

# def reverse_number(num):
#     a = 0
#     while num > 0:
#         digit = num % 10
#         a = a*10+digit
#         num = num // 10
#     return a 
# n = reverse_number(1234)
# print(n)


# Q 4 Write a function is_palindrome(num) that checks whether a number is a
# palindrome (same forward and backward).
# Example → 121 → True

# def is_palindrome(num):
#     original = num 
#     a = 0
#     while num > 0 :
#         digit = num % 10
#         a = a * 10 + digit
#         num = num // 10
#     if original == a :
#         return "Palindrome"
#     else:
#         return "Not Palindome"
# n = is_palindrome(121)
# print(n)



# Q5. Write a function armstrong(num) that checks if a number is an Armstrong 
# number.
# Example → 153 → 1³ + 5³ + 3³ = 153 → Armstrong

# def armstrong(num):
#     original = num
#     a = 0
#     while num > 0:
#         digit = num % 10
#         a = a + digit*digit*digit
#         num = num // 10
#     if original == a:
#         return "Armstrong"
#     else:
#         return "Not Armstrong"
# n = armstrong(153)
# print(n)

# Q 6 Write a function factorial_recursive(n) that calculates factorial using 
# recursion instead of loops.


# def factorial_recursive(n):
#     if n == 1:
#         return 1
#     else :
#         return n * factorial_recursive(n-1)
# a = factorial_recursive(4)
# print(a)             

# Q 7 Write a function sum_even_odd(lst) that takes a 
# list of numbers and returns the sum of even and odd numbers separately.

# def sum_even_odd(*args):
#     e = 0
#     o = 0
    
#     for num in  args :
#         if num % 2 == 0:
#             e += num
#         else :
#             o += num

#     return e , o 
# a = sum_even_odd(1,2,3,4,5,6,7,8,9)
# print(a)


# def sum_even_odd(*args):
#     e = []
#     o = []
    
#     for num in  args :
#         if num % 2 == 0:
#             e.append(num)
#         else :
#             o.append(num)

#     return e , o 
# a = sum_even_odd(1,2,3,4,5,6,7,8,9)
# print(a)



# def sum_all(*args):
#     total = 0
#     for num in args:
#         total+= num
#     return total

# print(sum_all(1,2,3,4,5))

# Q 7 Write a function find_max_min(lst) that returns both the
# maximum and minimum values from a list.

# def find_max_min(lst):
#     max_val = lst[0]
#     min_val = lst[0]

#     for i in lst:
#         if i > max_val:
#             max_val = i
#         elif i < min_val:
#             min_val = i

#     return max_val , min_val
# a = find_max_min([1,2,3,4,5])
# print(a)



# Q 9 Write a function count_vowels_consonants(text) that returns the count 
# of vowels and consonants in a given string.

# def  count_vowels_consonants(text):
#     vowels = ['A','a','E','e','I','i','O','o','U','u']
#     count_vowels = 0
#     count_consonent = 0

#     for char in text :
#         if char.isalpha():
#             if char in vowels:
#                 count_vowels += 1
#             else:
#                 count_consonent += 1
    
#     return count_consonent , count_vowels
# a = count_vowels_consonants("omkar")
# print(a)


# 🔹 Q10.

# Write a function fibonacci_recursive(n) that prints the Fibonacci series
# up to n terms using recursion.

# def fibonacci_recursive(n):
#     if n == 0 :
#         return 0
#     elif n == 1:
#         return 1
#     else:
#         return fibonacci_recursive(n-1)+fibonacci_recursive(n-2)
        
# n = 5

# for i in range(n):
#     print(fibonacci_recursive(i))

# Working

# fibonacci_recursive(4)
# = fibonacci_recursive(3) + fibonacci_recursive(2)

# fibonacci_recursive(3)
# = fibonacci_recursive(2) + fibonacci_recursive(1)
# = (fibonacci_recursive(1) + fibonacci_recursive(0)) + 1
# = (1 + 0) + 1 = 2

# fibonacci_recursive(2)
# = fibonacci_recursive(1) + fibonacci_recursive(0)
# = 1 + 0 = 1

# So fibonacci_recursive(4) = 2 + 1 = 3


