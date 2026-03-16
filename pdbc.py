# from django import db
# import mysql.connector

# # Connect to MySQL
# conn = mysql.connector.connect(
#     user='root',
#     password='Omkardalvi7755@',
#     host='localhost',
#     port=3306,
#     database='Medical'
# )
# if conn.is_connected():
#     print("Connected to MySQL Database")
# else:
#     print("Not Connected to MySQL Database")

# conn.close()
# print("connection closed")

"""# Create a cursor and test
cursor = conn.cursor()
cursor.execute("SELECT DATABASE();")
data = cursor.fetchone()
print("Connected to database:", data)"""

"""cur = conn.cursor()
cur.execute("Create Database Omkar")
cur.close()
conn.close()"""

"""cur = conn.cursor()

cur.execute("SHOW DATABASES") # This will show all the databases in the MySQL server as it will get the data and keep to it self so to show it need to print it
for data in cur: # This will print each database name
    print(data[0]) # This will print all the databases in the MySQL server , ANd this will give databases names in typle of 1 length so asf for data[0] th index for only names
cur.close()
conn.close()
"""

# # Create a cursor and test
# cur = conn.cursor()

# # creating table
# cur.execute("Use  oops")
# cur.execute( """Create TABLE IF NOT EXISTS tutorial(
#     Video_id INT PRIMARY KEY AUTO_INCREMENT,
#     Video_name VARCHAR(20) NOT NULL,
#     Video_views INT,
#     Watchtime Float
# )""")
# print("Table 'tutorial' created successfully")


# #Show table to verify 
# cur.execute("DESC tutorial")
# print("\nStructure of 'tutorial' table ")
# for column in cur.fetchall():
#     print(column)



# #unsing DESC
# cur = conn.cursor()
# cur.execute("DESC tutorial")
# print("\nDESCRIPTION OF 'tutorial':")
# for column in cur.fetchall(): # This will print all the column names and their data types
#     print(column)

# cur.close()
# conn.close()

# # instering data using commit () and handiling errors using rollback()
# cur = conn.cursor()
# sql = "INSERT INTO tutorial(Video_id,Video_name,Video_views,Watchtime)VALUES(105,'css basics',50000,600) "
# try :
#     cur.execute(sql)
#     conn.commit()
#     print("Data inserted successfully")
#     print(f"{cur.rowcount} rows inserted")
# except :
#     conn.rollback()
#     print("Data insertion failed")
# cur.close()
# conn.close()


# # Update and Delete
# cur = conn.cursor()
# sql = "UPDATE tutorial SET Video_name = 'mqsql tutorial' where Video_id=1100" 
# sql1 = "DELETE FROM tutorial where Video_id=101"
# try :
#     cur.execute(sql)
#     conn.commit()
#     print(f"{cur.rowcount} records are updated ")

#     cur.execute(sql1)
#     conn.commit()
#     print(f"{cur.rowcount} records are deleted ")
# except:
#     conn.rollback()
#     print("update or delete failed")
# cur.close()
# conn.close()


# " SELECT * FROM tutorial"

# cur = conn.cursor()
# sql = " SELECT * FROM tutorial"
# cur.execute(sql)
# data = cur.fetchall() # here we are storing the curcer data in the variable data,  fetchall() returns all the rows in a list of tuples
# for i in data : # i is a tuple it is the elements in the table which will be printed
#     print(i)

# cur.close()
# conn.close()

# Connected to MySQL Database
# (1100, 'mqsql tutorial', 15000, 10000.0)

# fetchone() and fetchmany()
 #using for loop
# cur = conn.cursor()
# sql = "select * from tutorial"
# cur.execute(sql)# for output of data which is present in cursor
# try :     # to avoid the unread result error as it comes when we do featchone() cause other data in cursor is not read or printed
#     n = int(input("Enter the number of rows : "))
#     for i in range(n): 
#         data1 = cur.fetchone()
#         if data1 == None :
#             continue
#         print(data1)
#     cur.close()
# except :  
#     print("unread result error found exception occured")
# conn.close()

# using while loopa and printing all
# cur = conn.cursor()
# sql = "select * from tutorial"
# cur.execute(sql)# for output of data which is present in cursor
# try :     # to avoid the unread result error as it comes when we do featchone() cause other data in cursor is not read or printed
#     while True:
#        data1 = cur.fetchone()
#        if data1 == None :
#           break
#        print(data1)
#     cur.close()
# except :  
#     print("unread result error found exception occured")
# conn.close()

# for fetchmany()

# cur = conn.cursor()
# sql = "select * from tutorial"
# cur.execute(sql)
# try:
#     data1 = cur.fetchmany(3) # this will return a only given number of data in the form of an list
#     print(data1)
#     cur.close()
# except :
#     print(F"unread result found exception occured")
# conn.close()


# # parameterized Query's
# cur = conn.cursor()
# sql_query = """INSERT INTO medicines(drug_id, drug_name, price, expriy)VALUES(%s,%s,%s,%s)"""
# n = int(input("Enter number of medicines :")) # here we allwise have to enter the number of medicines we need to enter so for automatic process w'ill use While loop
# for i in range(n):
#     drug_id = int(input("Enter the drug id : "))
#     drug_name = input("Enter the drug name:")
#     price = float(input("Enter the price:"))
#     date = input("Enter The Expriy date: ( yyyy-mm-dd):")
#     cur.execute(sql_query,(drug_id,drug_name,price,date))
#     conn.commit()
#     cur.close()

# if conn.is_connected():
#     conn.close()


#Using while loop

# # parameterized Query's

# cur = conn.cursor()
# sql_query = """INSERT INTO medicines(drug_id, drug_name, price, expriy)VALUES(%(drug_id)s,%(drug_name)s,%(price)s,%(expriy)s)"""
# # n = int(input("Enter number of medicines :")) # here we allwise have to enter the number of medicines we need to enter so for automatic process w'ill use While loop
# while True :
#     drug_id = int(input("Enter the drug id : "))
#     drug_name = input("Enter the drug name:")
#     price = float(input("Enter the price:"))
#     expriy_date = input("Enter The Expriy date: ( yyyy-mm-dd):")
#     cur.execute(sql_query,{'drug_id': drug_id,'drug_name':drug_name,'price':price,'expriy':expriy_date})
#     conn.commit()
#     ans = input("Do you want to add more medicines:(y/n:)").lower() # here we are converting the user input to lower case so that we can compare it with y or n
#     if ans !='y':
#         print("Thank you for your response")
#         break
#     print("-"*50)
# cur.close()
# if conn.is_connected():
#     conn.close()






