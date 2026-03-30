#1. Write a program to find the greatest of four numbers entered by the user.

num1 = int(input("Enter number 1:"))
num2 = int(input("Enter number 2:"))
num3 = int(input("Enter number 3:"))
num4 = int(input("Enter number 4:"))

if(num1>num2 and num1>num3 and num1>num4 ):
    print("greatest among four numbers num1 :",num1)
elif(num2>num1 and num2>num3 and num2>num4):
    print("greatest among four numbers num2 :",num2)
elif(num3>num1 and num3>num2 and num3>num4):
    print("greatest among four numbers num3 :",num3)
else:
    print("greatest among four numbers num4 :",num4)           


#we can also do this by max function

n1 = int(input("Enter number 1:"))
n2 = int(input("Enter number 2:"))
n3 = int(input("Enter number 3:"))
n4 = int(input("Enter number 4:"))

gratest = max(n1,n2,n3,n4)

print("greatest among four number is ",gratest)     

