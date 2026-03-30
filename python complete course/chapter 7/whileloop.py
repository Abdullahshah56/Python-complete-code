                                         ## loops in python

##while loop

i = 0
## This loop will run as long as i is less than 6
while(i<6):                                       # Note: 6 is not included
    print(i)                                      # Prints the current value of i
    i += 1                                        # Increments i by 1 in each iteration

print()                                           #print blank space for better output separtion



#Quick Quiz:  Write a program to print the content of a list using while loops.     
list = ['a','b','c']
i = 0
# Loop runs until i reaches the length of the list
while(i<len(list)):
    print(list[i])                                  # Prints the current item at index i
    i += 1                                          # Move to the next index

print()
