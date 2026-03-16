
   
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




