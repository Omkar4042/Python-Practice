# 1.Print numbers from 0 to 4 using range.
# for i in range (5):
#     print(i)

# Print numbers from 3 to 7 using range.
# for i in range (3,8):
#     print(i)

# Print all even numbers from 2 to 10 using range.
# for i in range (0 , 10 ,2):
#     print(i)


# # Create a list of numbers from 5 to 9 using range and list().

# num = list(range(5,10))
# print(num)



# # Print numbers from 10 down to 1 using range.

# for i in range (10,0,-1):
#     print(i)


# Print every 3rd number from 0 to 15.

# for i in range(0,16,3): # -3 is creating a infinit loop
#     print(i)


   
# Create a list of multiples of 5 from 5 to 50.

# for i in range(5,51,5):
#     print(i)



# Print squares of numbers from 1 to 5 using range.
# for i in range(1,6):
#     print(i**2)


# Print the sum of numbers from 1 to 10 using range (no sum() function).

# sum = 0
# for i in range(1,11):
#     sum +=i
# print(sum)

# Print all numbers from 100 to 50 that are divisible by 10.
# for i in range(100,51,-10):
#     print(i)

# Print a countdown from 5 to 0, then print "Blast off!".

# for i in range(5,0,-1):
#     print(i)
# print("Blast OFF")
# need to use -1 for reverse print


# Q1. Given "Data Science", print:
# All characters in uppercase

# Replace " " with "-"

# First 4 letters using slicing
#1
# word = "DATA SCIENCE"
# print(word.upper())

# #2
# word = "DATA SCIENCE"
# print(word.replace( " ", " - "))

# DATA - SCIENCE
#3
# word = "DATA SCIENCE"
# slice = word[0:5]
# print(slice)

# Q2. Check if "apple" is present in "I like apple pie" (Hint: use in)

# text = "I Like apple Pie"
# check = "apple"
# for app in text :
#     if app in check:
#         print("True")
#         # break

#gpt code
# text = "I Like Apple Pie"
# check = "apple"

# # Convert both to lowercase so case differences don't matter
# text_lower = text.lower()
# check_lower = check.lower()

# # Loop through positions in text
# for i in range(len(text_lower) - len(check_lower) + 1):
#     # Slice the text from i to i+length_of_check
#     part = text_lower[i : i + len(check_lower)]
#     if part == check_lower:
#         print("Found at position:", i)


# ✍️ Your Turn – Try these:
# Q3. From list [1, 2, 3, 4, 5], create:
# A new list with only odd numbers

# A new list with each number doubled

# Q4. Given a sentence "hello world", return a list of each letter repeated twice using list comprehension.
# ➡️ Output: ['hh', 'ee', 'll', 'll', 'oo', ' ', 'ww', 'oo', 'rr', 'll', 'dd']

# Q3
#1
# list = [1,2,3,4,5]
# Odd_list = list[ : : 2]
# print(Odd_list)

# #2
# list = [1,2,3,4,5]
# square_list = [i** 2 for i in list]
# print(square_list)

