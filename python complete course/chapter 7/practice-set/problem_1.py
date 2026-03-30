#1. Write a program to print multiplication table of a given number using for loop. 

table_of_number = int(input("Enter number you wannt tabel :"))

for t in range(1,10+1):
    print(f"{table_of_number} X {t} = {table_of_number*t}")

print()                                         # blank space for better output separation
