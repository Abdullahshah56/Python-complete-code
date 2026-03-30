## forloop
# Using for loop with range function
# range(1, 6) generates numbers from 1 to 5 (6 is excluded)
for i in range(1,6):                                      # range start from 1 to 5
    print(i)

print()



##A for loop is used to iterate through a sequence like list, tuple, or string [iterables] 
#list
list_1 = ["peter",22,True]
# Iterates over each item in the list and prints it
for items in list_1:
    print(items)

print()



#tuple example
tuple_1 =(1,"nine",32)
# Iterates over each item in the tuple
for item in tuple_1:
    print(item)

print()



#string example
str_1 = 'hello'
# Iterates over each character in the string
for i in str_1:
    print(i)

print()



##forloop with else statment
li = ['x','y','z']
for i in li:
    print(i)
else:
    print("done")                      # this is printed when the loop exhausts!

print()
