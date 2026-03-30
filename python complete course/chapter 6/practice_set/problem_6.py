# 6. Write a program to calculate the grade of a student from his marks from the 
#following scheme: 
#90 – 100 => Ex 
#80 – 90 => A 
#70 – 80 => B 
#60 – 70  =>C 
#50 – 60 => D 
#<50        
#=> F 

numbers = int(input("Enter numbers :"))

if (numbers >= 90 and numbers <=100):
    print("Excelent")
elif(numbers >= 80 and numbers < 90):
    print("A")
elif(numbers >= 70 and numbers < 80):
    print("B")
elif(numbers >= 60 and numbers < 70):
    print("C")
elif(numbers >= 50):
    print("D")
else:
    print("Falied")                    
