#10. Write a program to print multiplication table of n using for loops in reversed order. 

table_of_number = int(input("Enter number you wannt tabel :"))

for t in range(10,0,-1):
    print(f"{table_of_number} X {t} = {table_of_number*t}")

print()                                         # blank space for better output separation


# usng while loop

number_t = int(input("enter n :"))

i = 10
while (i>=1):
    print(number_t,"X",i,"=",number_t*i)
    i -= 1