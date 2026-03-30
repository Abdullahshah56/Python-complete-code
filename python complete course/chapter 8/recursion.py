#Recursion is a function which calls itself

def factorial(n):
    if (n == 0 or n == 1):
        return  1
    else:
        return n * factorial(n-1)   
    
user_input = int(input("Enter number for factorial ="))      
print(f"factorial of {user_input} is {factorial(user_input)}")