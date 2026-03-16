# Q1.
# Create 3 variables:
# name = "Rahul", age = 21, salary = 25000.50
# Print all three values in one line.

# OUTPUT
# name , age, salary = "Rahul", 21, 25000.50
# print(name, age, salary)  # Output: Rahul 21 25000.5


# Q2.
# Assign the value 5 to a variable called x and then update it by adding 3 to it.
# Print the final value of x.

# x = 5
# x = x + 3 
# print(x)

# Q3.
# Create a list called fruits with these elements: "apple", "banana", "orange"
# Print the second element.

# fruits = ["apple","banana","orange"]
# print(fruits[1])

# Q4.
# Create a tuple named colors with values "red", "green", "blue"
# Print the last element of the tuple.

# colour = ("red","green","blue")
# print(colour[2]) 
# why it is working when i put [] insted of () ?  


# Q5.
# Create a dictionary named emp with the following values:

# "name" : "John",
# "age" : 30,
# "city" : "Delhi"
# Print the value of the "city" key.


# emp = {"name" : "John", "age" : 30,"city" : "Delhi"}
# print(emp["city"])
# why is it working even when we put it in strng

# Practice Set B – Same Concept, Slightly Different Logic
# Q1.
# Create 2 variables:
# a = 10, b = 3
# Swap their values using a third variable and print the result.

# a = 10
# b = 3
# c= 7
# a = a-c # now a = 3 
# b= a+c # now b = 10
# print("a :",a)
# print("b :", b)


# c = a      # instead of c = 7
# a = b
# b = c


# Q2.
# Create a list: numbers = [4, 8, 12, 16]
# Print the sum of the first and last elements.
# numbers = [4, 8, 12, 16]
# a = numbers[0]
# b = numbers[3]
# c = a+b
# print(c)

# Q3.
# Create a string variable with value "python"
# Print only the middle two characters ("th")
# slice = "python"
# print(slice[-4:4:])

# slice = "python"
# print(slice[2:4])


# Q4.
# Create a dictionary called marks = {"Math": 90, "Science": 85, "English": 88}
# Add a new key "History" with value 80, then print the dictionary.
# marks = {"Math": 90, "Science": 85, "English": 88}
# marks["History"] = 80
# print(marks)

# marks = {"Math": 90, "Science": 85, "English": 88}
# marks.update({"Math": 90, "Science": 85, "English": 88 ,"History" : 80 })
# print(marks)


# Q5.
# Create a tuple: t = (2, 4, 6, 8, 10)
# Print the length of the tuple using the len() function.
# t = (2,4,6,8,10)
# print(len(t))


# 🔹 Practice Set C – Interview Level Questions

# Q1.
# Take two variables a = 5.0 and b = "10"
# Convert both to integers, add them, and print the result.

# a = 5.0
# b = "10"
# a = int(a)
# b = int(b)
# print(a+b)

# Q2.
# Create a dictionary called employee = {"name":"Ajay", "salary":50000}
# Increase the salary by 10% and update the dictionary.

# employee = {"name":"Ajay", "salary":50000}
# employee["salary"]=55000
# print(employee)

# GPT 

# employee["salary"] = employee["salary"] * 1.10



# Q3.
# Create a list with the values [1, 2, 3, 4, 5].
# Replace the middle element (3) with the value 10.
# Print the updated list.

# ls = [1, 2, 3, 4, 5]
# ls.pop(2)
# ls.insert(2,10)# .insert(IndexVale,element)
# print(ls)

# GPT 
# ✅ Q3 — Replace middle element

# Perfect approach using pop() + insert() ✅
# (You could also do direct assignment: ls[2] = 10, but your method is still correct)


# Q4.
# Get user input for a number (as a string) and print:

# the data type before conversion

# the data type after converting it to an integer
# data = input("enter you number : ", )
# print(data)
# print(type(data))

# data = int(data)
# print(data)
# print(type(data))

# OUTPUT 
# enter you number : 20
# 20
# <class 'str'>
# 20
# <class 'int'>

# Q5.
# Given a tuple:
# values = (10, 20, 30, 40, 50)
# Create a new list that contains the first, third, and last elements of the tuple.
# values = (10, 20, 30, 40, 50)
# val = []
# val.append(values[0])
# val.append(values[2])
# val.append(values[4])
# print(val)









