#4. Write a program to find whether a given number is prime or not.
check_number = int(input("Enter number you want to check :"))

if(check_number < 2 ):
    print(check_number,"is not prime number ")

for i in range(2,check_number):
    if (check_number % i == 0):
        print(check_number,"not prime")
        break
else:
    print(check_number," is prime")       

print()
