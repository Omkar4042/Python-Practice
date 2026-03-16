# 2. How to "Never Forget" Syntax (The 3-2-1 Rule)
# If you solved a reverse_string logic today, do this:

# 3 Minutes: Explain the logic out loud to an invisible student.

# 2 Hours later: Write the code again from memory on a piece of paper (not a laptop).

# 1 Day later: Try to write the same logic but in a different language (like JavaScript) or using a different loop (like while instead of for).

# Logic is language-independent. If you know how to reverse a string in your head, you can do it in Python, JS, or C++.


# do coding practice with goole AI 


# def reverse_string(s):
#     reversed_str = ""

#     for i in range(len(s) - 1, -1, -1):
#         reversed_str += s[i]

#     return reversed_str


# print(reverse_string("hello"))



# def reverse_string(n) :
#     reversed_str = ""

#     for i in range(len(n) - 1 , -1 , - 1) :
#         reversed_str += n[i]

#     return reversed_str

# print(reverse_string("python"))


# make a func 
# a variable with empty string 

# a for loop with range starting from length - 1 so last letter , and stop after 1 st letter so stop after 0 so - 2 , and need to come backwards so - 1 
# so range(len(n) - 1 , - 1 , - 1) :

# keep adding all letter to variable with empty staring + = 

# return the variable created  , and return should be out of loop or only 1 char will be returned 


# 1 

# def reversed(n):
#     rev = ""

#     for i in range(len(n) - 1 , - 1  , - 1) :
#         rev += n[i]

#     return rev 
    
# print(reversed("Python"))


# def revervse(rev):
#     s=""
#     for i in rev:
#         s=i+s
#     return s
# print(revervse("aniket"))


# def rev(a):
#     ra=a[::-1] 
#     return ra 
# print(rev("omk"))

# Method 2 


# make a func 
# return in input variable by slicing it backwards using -1 at end so start at 1 so empt , go till last so empty and start in reverse order so -1 

# and print the func by giving input 


# 2 

# def reversedstr(n):
#     return n[ : : -1] 

# print(reversedstr("CarOm"))



# def backwards(n):
#     return n[ : : -1]

# print(backwards("niraj"))

###############################################
# Reversed for Number  

# def reverse_number(n):
#     reversed_num = 0

#     while n > 0:
#         digit = n % 10
#         reversed_num = reversed_num * 10 + digit
#         n = n // 10

#     return reversed_num


# print(reverse_number(121))

# a func for rev 
# then a variabel like rev with 0 as value 

# while loop till input become 0  so while n > 0 

# 1 variable like digit which gets the last digit by using % module which gives the last digit of numvber 
# then the variable with value 0  like rev so * it with 10 shift the digit left and add the then digit to it the last digit extracted so addiing value to it 
# then remove last digit of og no so n = n floor divided by 10 as its been added use floor division for it returns value wiht no dicimal value 
# return the rev the 1 variable with 0 value made 
# here in while loop only 1 variable is to be created not more 

# def backwards(n):
#     rev = 0

#     while n > 0 :
#         last_digit = n % 10 
#         rev = rev * 10 + last_digit 
#         n = n // 10 
    
#     return rev 

# print(backwards(5463))

# def backwards(n) :
#     rev = 0

#     while n > 0 :  
#         last_digit = n % 10  // reminder
#         rev = rev * 10 + last_digit // shifting left and adding value
#         n = n // 10 ,  removing last value 
#     return rev
# print(backwards(98765))
 
########################################################
# 2  Palindrome for str
 
# 1 
# def is_palindrome(n):
#     if n == n[ : : -1] :
#         return True
#     else :
#         return False

# print(is_palindrome("121"))



# def identical(n):
#     if n == n[ : : -1]:
#         return True
#     else : 
#         return False

# print(identical("madam"))

# 2 

# def is_palindrome(s):
#     reversed_str = ""

#     for i in range(len(s) - 1, -1, -1):
#         reversed_str += s[i]

#     if s == reversed_str:
#         return True
#     else:
#         return False


# print(is_palindrome("madam"))

# def identical(n):
#     rev = ""

#     for i in range(len(n) - 1 , -1 , -1):
#         rev += n[i]

#     if n == rev:
#         return True
#     else :
#         return False
# print(identical("MadaM"))

########################
# Palindrome for num

# def identical(n) :
#     num = n 
#     rev = 0

#     while n > 0:
#         digit = n % 10
#         rev = rev * 10 + digit
#         n = n // 10 

#     if num == rev :
#         return True 
#     else: 
#         return False

    
# print(identical(121)) 


# def backwards(n):
#     rev = 0

#     while n > 0 :
#         last_digit = n % 10 
#         rev = rev * 10 + last_digit 
#         n = n // 10 
    
#     return rev 

# print(backwards(5463))

######################################

# Prime No.

# def is_prime(n):
    
#     if n <= 1:
#         return False

#     for i in range(2 , n):
#         if n % i == 0 : 
#             return False

#     return True
        
# print(is_prime(7)) 

##########################
# using ** 0.5 

# maths rule 
# X^1/2 = sqrt X
# n ** 0.5 tells py to find a no. that when x by itself is equla to n 
# here output will allwise be in float 


# def is_prime(n):
#     num = n**0.5

#     if n <= 1:
#         return False

#     for i in range(2,  int(num + 1)):
#         if n % i == 0:
#             return False

#     return "is prime"

# user_num = int(input("Enter a Number "))
# print(is_prime(user_num))

# def is_prime(n):
#     num = n**0.5

#     if n <= 1:
#         return False

#     for i in range(2, int(num + 1)):
#         if n % i == 0:
#             return False

#     return True

# print(is_prime(19))


# n = int(input("Enter a number : "))

# if n <= 1:
#     print("Not a Prime Number")

# else:
#     for i in range(2 , n):
#         if n % 1 == 0 :
#             print("Not a prime no")
#             break # as if find any divisor then stop and previous line prints not a prime
#     else:
#         print("prime")

# to use input func need to hit ENTER not run button 


############
# using math library

# import math

# def is_prime(n):

#     if n <= 1:
#         return False

#     for i in range(2, int(math.sqrt(n)) + 1):
#         if n % i == 0:
#             return False

#     return True


# print(is_prime(29))

#########
# 4 factorial 


# n = int(input("enter  a number : "))

# factorial = 1 

# for i in range( 1 , n + 1 ) :
#     factorial = factorial * i

# print("Factorial is : " , factorial)

# Steps 

# take input in n 

# make a variable factorial with value 1 
    
# use for loop with a range from 1 to input +1
# then incress value of factorial like factorial =  factorial * i 

# then print 

# n = int(input("enter input : "))

# factorial = 1 

# for i in range(1 , n + 1):
#     factorial = factorial * i 

# print(factorial)

# IN function form 
# def factorial(n):

#     factorial = 1 

#     for i in range(1 , n + 1):
#         factorial = factorial * i

#     return factorial

# print(factorial(3))

# we can use range but its prefered to use a external variable insted of range 
# we mostly use range in for loop 

# n = int(input("Enter input : "))

# factorial =  1 
# i = 1 

# while i <= n: 
#     factorial = factorial * i
#     i += 1
# print(factorial)

# Steps : 
# inupt 
# a variable factorial =  1 
# then another variable i for incressing count 
# while loop 
# check or run it till i is less then n 
# in while loop incress factorial value by * i 
# and incress i's value so when i become more then n then while loop stop 
# print factorial     

# n = int(input("Enter input number please : "))

# factorial = 1
# i = 1 

# while i <= n :
#     factorial = factorial * i 
#     i += 1
# print(factorial)

# n = int(input("Enter number : "))

# factorial =  1
# i = 1 

# while i <= n:
#     factorial  = factorial * i 
#     i += 1 
# print(factorial)


##########################


# Fibonacci series 

# n = int(input("Enter number of terms: "))

# a = 0
# b = 1

# for i in range(n):
#     print(a, end = " ")
    
#     c = a + b
#     a = b
#     b = c

# Steps : 
# take input 
# 2 variables , a = 0 and b = 1 

# then for loop when i in in range of given input n 
# rule : give output 1st then incress value for next number in series 

# like make a 3 rd variable c.
# after printing a , incress like 
# c = a + b 
# then shift value of a like a = b 
# then shift value of b like b = c 
# we make c so incress b later 

# def  fibonaci_series(n):

#     a = 0 
#     b = 1

#     for i in range(n):
#         print(a , end=" ")

#         c = a + b 
#         a = b 
#         b = c 
#     return a

# print(fibonaci_series(5))

# take input for it 

############################################
# how to add two dict without .update
# dict1 = {"a": 1, "b": 2}
# dict2 = {"c": 3, "d": 4}

# merged = {**dict1, **dict2}
# print(merged)

# merged = dict1 | dict2 

# print(merged)


# combine = dict1 | dict2
# print(combine)

# IMP to merged dict we can do with | union operator and using ** to unpack dict elements and put in new dict like spread operator 

#####################################
# second largest number 

# def second_largest(nums):

#     largest = nums[0]
#     second = nums[0]

#     for i in nums:
#         if i > largest:
#             second = largest
#             largest = i

#         elif i > second and i != largest:
#             second = i 
    
#     return second

# numbers = [1,2,3,4,5,6,7]

# print("Second Largest", second_largest(numbers))

# now 
# make 2 varible largest n second 
# for i in nums go through all values in num 
# if i > largest then second_largest = largest and largest = i 
# elif condition , i current no > second_largest and i != largest 
# then second_largest  = i so if i is smaller then largest but greater then 
# second_largest that case is also covered 

# for i in nums: 
#     second = largest 
#     largest = i 

# elif i > second and != largest:
# second = i 


############################################
# 2 
# def second(nums):

#     nums = list(set(nums))
#     nums.sort(reverse=True)

#     return nums[1]

# numbers = [1,2,3,4,5,6,7,8] 
# print(second(numbers))



# Steps
# convert to set remove dup
# then convert to list 
# then sort and arrange in desc order by reverse=true in sort 


#############################
# remove duplicate form str 

# def remove_duplicate(s):
    
#     result = ""

#     for char in s:
#         if char not in result:
#             result += char 

#     return result
# text = "aaabbbdddccc"

# print(remove_duplicate(text))

# make a function
# store empty str in  aa variable 
# for loop 
# through char in given str  , , loop can go through each individual letter in a word
# if char are not in result , empty varialbe 
# then += put char in it 
# return outside loop 
# then make str 
# and print 

#################
2 
# convert to set and on "" use .join

# text = "aaabbbdddccc"

# result = "".join(set(text))
# print(result) 


############################
# count digit in no.

# n = int(input("number"))

# count = 0

# while n > 0:
#     n = n // 10 # removing last digit
#     count += 1


# print("Digits", count)


# or 
# 2 
# nums = input('enter number')
# print(len(nums))

#########################################
# maxinum number

# numbers = [2,3,4,5,6,6]

# max_num = numbers[0]

# for i in numbers:
#     if i > max_num:
#         max_num = i 
# print("Maximum", max_num)

# #############
# # 2
# numbers = [2,3,4,5,6,6]
# print(max(numbers))


#####################################
# nums = int(input("Enter number"))

# sum_nums = 0

# while nums > 0:
#     digit = nums % 10 # last digit 
#     sum_nums += digit
#     nums = nums // 10 

# print("Sum of numbers is ", sum_nums)

#########################
# largest  in list 

# num = [1,2,3,4,5,6,9]

# largest = num[0]

# for i in num :
#     if i > largest:
#         largest = i 

# print("Largest", largest)


#########################################
# 2 
# num = [1,2,3,4,5,6,9]
# print(max(num))

# def even_odd(nums):

#     even = []
#     odd = []

#     for i in nums:
#         if i % 2 == 0 :
#             even.append(i)
#         else : 
#             odd.append(i)
#     return  even , odd

# # nums = [ 1, 2,3, 4, 5, 6,  7, 8, 9 , 10]
# print(even_odd([ 1, 2,3, 4, 5, 6,  7, 8, 9 , 10]))


###################################################
# largest among three  

# # Taking user input
# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))
# num3 = float(input("Enter third number: "))

# # Finding the largest using the max() function
# largest = max(num1, num2, num3)

# print(f"The largest number is: {largest}")


# 2 

# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))
# num3 = float(input("Enter third number: "))

# if (num1 >= num2) and (num1 >= num3):
#     largest = num1
# elif (num2 >= num1) and (num2 >= num3):
#     largest = num2
# else:
#     largest = num3

# print(f"The largest number is: {largest}")


# 3 

# def find_largest(a, b, c):
#     # 1. Put the 3 numbers in a list
#     nums = [a, b, c]
    
#     # 2. Assume the first number is the largest
#     largest = nums[0]
    
#     # 3. Use a loop to compare each number
#     for n in nums:
#         if n > largest:
#             largest = n
            
#     return largest

# # Example usage:
# result = find_largest(10, 50, 25)
# print(f"The largest number is: {result}")


################################################
# Common in two lists 


# def find_common(list1, list2):
#     common = []
#     # 1. Loop through every item in the first list
#     for item in list1:
#         # 2. Check if it's in the second list AND not already added
#         if item in list2 and item not in common:
#             common.append(item)
#     return common

# # Example usage:
# list_a = [1, 2, 3, 4]
# list_b = [3, 4, 5, 6]

# print(f"Common elements: {find_common(list_a, list_b)}")



# 2 

# def find_common(list1, list2):
#     # Convert lists to sets and find the intersection (&)
#     common = set(list1) & set(list2)
#     return list(common)

# # Example
# list_a = [1, 2, 3, 4]
# list_b = [3, 4, 5, 6]

# print(f"Common items: {find_common(list_a, list_b)}") 

# def first_non_repeating(s):
#     # 1. Count how many times each character appears
#     counts = {}
#     for char in s:
#         counts[char] = counts.get(char, 0) + 1
    
#     # 2. Find the first character that only appeared once
#     for char in s:
#         if counts[char] == 1:
#             return char
            
#     return None

# # Test with "swiss"
# print(first_non_repeating("swiss"))  # Output: w


###############################
# stare pramid 
# rows = 5

# for i in range(1, rows + 1):
#     # Inner loop for spaces
#     for j in range(rows - i):
#         print(" ", end="")
    
#     # Inner loop for stars
#     for k in range(2 * i - 1):
#         print("*", end="")
    
#     # New line after each row
#     print()

# for loop outter i: total no, of time the loop will iterate 
# for loop j : givgives spaces in drecsing order es 
# for loop k , to print starts in odd no. as to make a star we need a odd num in incressing order so  2  * i - 1 
# step - 1 means when loop running backwards then its from 5 to 0 
# if without it will try to go to 6 next num nut its out of stop 0 given so 
# we give - 1 which tells py to -1 to give next num , its not to skip 1 num and print next 
# in case of 1 to 6 and step 2 py will add 1 + 1 2 each  then give next num so i feals skeped 
# if in step we give 1 till will do not give output as expected as default step is 1 


########################################
# reversed prymid 

# rows = 5 

# for a in range(1, rows + 1):

#     for b in range(rows - a):
#         print(" ", end="")
    
#     for c in range(2 * a - 1):
#         print("*", end="")
    
#     print()

# for i in range(rows - 1 ,0  ,-1 ):

#     for j in range(rows - i ) :
#         print(" " , end="")

#     for k in range(2 * i - 1):
#         print("*", end="")
    
#     print()



###################################################
#  Count occurrences/ frequency  ,  of element / characters 
# and return 1 non repeating character 


# text = "swiss"
# freq = {}
# count = []
# for char in text:
#     if char in freq:
#         freq[char] += 1  # If already in scorecard, add 1
#     else:
#         freq[char] = 1   # If new, start the count at 1

# for char in freq:
#     if freq[char] == 1 :
#         print(char) 
#         break 


# print(freq)


#######################################
# 2 
# def freq(str1):

#     counts = {}

#     # 1. Count letters in the first string
#     for char in str1:
#         counts[char] = counts.get(char, 0) + 1

#     return counts
# print(freq("Omkar"))


###############################################
#  Check if two strings are anagrams 

# def check_anagram(str1, str2):
#     # If lengths are different, they can't be anagrams
#     if len(str1) != len(str2):
#         return False

#     counts = {}

#     # 1. Count letters in the first string
#     for char in str1:
#         counts[char] = counts.get(char, 0) + 1

#     # 2. Subtract counts using the second string
#     for char in str2:
#         if char in counts:
#             counts[char] -= 1
#         else:
#             return False # Found a letter that wasn't in str1

#     # 3. If all counts are zero, they are anagrams
#     for val in counts.values():
#         if val != 0:
#             return False

#     return True

# # Test
# print(check_anagram("silent", "listen")) # True


########################################################
# remove from string 

# def remove_spaces(text):
#     result = ""
#     # 1. Loop through every character in the string
#     for char in text:
#         # 2. Check if the character is NOT a space
#         if char != " ":
#             # 3. Add non-space characters to our result
#             result += char
#     return result

# # Test
# print(remove_spaces("Hello World Python"))  # Output: HelloWorldPython



# Remining to learn  :
#  Strong number
#  GCD of two numbers
# Armstrong number
# Move zeros to end
# Missing number in array
# Pair with given sum
# Most frequent element 
# array rotation 



# Idea 1: The "Secure Vault" (Focus: Strings, Exceptions, & Logic)
# This project starts with basic string manipulation and ends with a full-stack Auth system.

# Coding Question (Logic): Write a function to check if a password is "Strong" (must have 1 uppercase, 1 digit, 1 special char). Use a loop to check each character.

# OOPS Concept: Create a User class. Use Encapsulation (private variables like __password) to ensure the password can't be accessed directly.

# Exception Handling: Wrap the password input in a try...except block to catch a custom WeakPasswordError.

# Django/React Integration:

# Django: Create a Signup API. Use your logic function to validate passwords before saving them to the SQL database.

# React: Build a form with HTML/CSS. Use JS to show a "Strength Meter" (red/yellow/green) as the user types.




# Write a function to check if a password is "Strong"
# (must have 1 uppercase, 1 digit, 1 special char). 
# Use a loop to check each character.


# func
# pass in str  
# check 8 char long 
# should have 1 num 
# and one specia char 

# Project notes 
# when we will make front end then give option for special char
# like "@#$%"
#   

# Stuff learned 
# f string {}
# can use .isnumeric for checking nums in mixed str like password 

# any()
# any() , has_upper = any(char.isupper() for char in password)
# like if any char in password meet the requirement or even 1 char is meeting requirement the return true

# Checking Conditions 1 
# to check without we can use between way like 
# for lowercase : if 'a' <= char <= 'z';
#     has_lower = True
# same for : if 'A' <= char <= 'Z' Upper case 
# same for : if '0' <= char <= '9' numbers 

# Checking Conditions 2 
# or can hard code it like lower case  if char in "abcdefghijklmnopqrstuvwxyz":
# same for upper case 

# Numbers: if char in "0123456789":

# Question's 
# self.validate_password(password)  why use here









   
class PasswordValidationError(Exception) :
    pass

class User:
    
    def __init__(self, username , password) :
        self.username = username
        self.validate_password(password) ## this is calling the func validate_password no need to call it in bottom 


    def validate_password(self, password):
                            
        has_num = False
        has_special = False
        has_len = False
        has_upper =  False
        has_lower = False

      

        if len(password) >= 8 : # using password the input argument not the private variable 
            has_len = True 
            
                                
        for char in password : 
             if char.islower(): has_lower = True
             if char.isupper() : has_upper = True
             if char.isnumeric() :has_num = True
             if char in "@#$%" : has_special = True
                                
             

          
        if has_len == True and has_special == True and has_lower == True and has_upper == True and  has_num == True :
            self.__password = password # making a private variable after checking 
            print("Password formate is correct ")
            return True # why 



        if not has_len : raise PasswordValidationError("password must be more than 8 characters")
        if not has_lower : raise PasswordValidationError("password must have a  small letters")
        if not has_num : raise PasswordValidationError("password must have a number")
        if not has_special : raise PasswordValidationError("password must have a special character")
        if not has_upper : raise PasswordValidationError("password must have a  capatil letters")
                            
        return has_len and has_special and has_num and  has_upper and has_lower
       
############## save to file 
    def save_to_file(self):

        with open("database.txt", "a") as file:
              file.write(f"\n {self.username} and {self.__password} ")
              print(f"Data for {self.username} has been saved to database.txt")
                
             
#### Check Login Function 

       
def check_login(name) :

    try :
         
        with open("database.txt", "r") as file :
            context =  file.read()
            
            if name in context:
                return f"user found : {name}" 
            else:
                return("user is not registered")
    except FileNotFoundError :
         return "No user registered yet"




################################
# Working Engine 
while True :
        choice = input("Enter 1 for Registration , 2 for Login , 3 Exit : ")


        if choice == "1" :
                Name_details =   input(" enter name :  ")
                Password_details =   input(" enter  Password , *Note : password must contain  upper case letter , lower case letter , number and a special character : ")
                
                try :
                     p1 = User(Name_details , Password_details )
                     p1.save_to_file()

                except  PasswordValidationError as e:
                    print(f"caught an error : {e}")

                except FileNotFoundError :
                    print("File not found")
                except AttributeError :
                    print("This error will fire when we are using a variable but have not defined it yet ")



        elif choice == "2":
                user_name = input("Enter use name to check registration : ")
                print(check_login(user_name))


        elif choice == "3" :
            break




#  "User Management System"

# The "Grand Finale" Challenge 🏆
# You have all the pieces now! Let's combine them into a Real Program Loop.
# Your Goal:
# Create a while True loop that asks the user for a choice:
# Register: Ask for username and password, create a User object (which validates it), and then call .save_to_file().
# Login: Ask for a username and call your check_login(name) function.
# Exit: Break the loop.
# Example Structure:


# p1.validate_password("Omkar@123")

# print(p1.password) # printing the password as its not private 

# try:
#    print(validate_password("Omkar@123"))
# except PasswordValidationError as e :
#     print(f"Caught an error : {e}")





        # try :
        #     p1 = User(Name_details , Password_details )

        #     p1.save_to_file()

        # except  PasswordValidationError as e:
        #         print(f"caught an error : {e}")

        # except FileNotFoundError :
        #         print("File not found")
        # except AttributeError :
        #     print("This error will fire when we are using a variable but have not defined it yet ")

