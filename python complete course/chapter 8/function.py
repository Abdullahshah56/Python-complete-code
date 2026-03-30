                              ## chapter 8 fuction and recursion

#function definition
def add():
    print("hello")

#calling part
add()
add()


#Quick Quiz:  Write a program to greet a user with “Good day” using functions. 
name = input("Enter name :")
def greeting():
    print("welcome !",name)

greeting()


#function with parameter
def greetings(name):
    print("welcome ! ",name)

greetings("lucifer")


#function with default perameter value

def g(name="stranger"):
    print("hello",name)

g()    


#function with return value

def add(a,b):
    sum = a+b
    return sum
sum_of = add(2,4)
print(sum_of)