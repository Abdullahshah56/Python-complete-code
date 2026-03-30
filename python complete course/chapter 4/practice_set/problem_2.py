#2. Write a program to accept marks of 5 students and display them in a sorted manner.

marks = []

s1 = int(input("Enter marks :"))
marks.append(s1)
s2 = int(input("Enter marks :"))
marks.append(s2)
s3 = int(input("Enter marks :"))
marks.append(s3)
s4 = int(input("Enter marks :"))
marks.append(s4)
s5 = int(input("Enter marks :"))
marks.append(s5)
marks.sort()
print("student_marks",marks)                             #student_marks [670, 800, 900, 1100, 1200]
print()                                                  #for space in output
