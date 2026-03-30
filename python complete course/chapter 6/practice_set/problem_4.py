#4. Write a program to find whether a given username contains less than 10 characters or not. 

user_name = input("Enter username : ")

if(len(user_name) < 10):
    print(True, user_name, " contain", len(user_name), "character")
else:
    print(False, user_name," contain", len(user_name), "character")    
