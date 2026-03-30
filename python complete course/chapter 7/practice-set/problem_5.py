#5.Write a program to calculate the factorial of a given number using for loop   

factorial_num = int(input("number for factorial :"))

factorial = 1
if factorial_num < 0:
    print("factorial is not defined for negitive number")
elif factorial_num == 0:
    print("factorial of 0 is 1")
else:
    for i in range(1,factorial_num+1):
        factorial*=i
    print("factorial of ",factorial_num,"is",factorial) 

print()

