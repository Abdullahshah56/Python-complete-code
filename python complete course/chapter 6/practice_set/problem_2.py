#2. Write a program to find out whether a student has passed or failed if it requires a total of 40% and at least 33% in each subject
#  to pass. Assume 3 subjects and take marks as an input from the user.     

sub1 = int(input("Enter marks 1:"))
sub2 = int(input("Enter marks 2:"))
sub3 = int(input("Enter marks 3:"))

total_marks = 300
max_marks_per_subject = 100
result = (sub1+sub2+sub3)/total_marks*max_marks_per_subject
print("percentage =",round(result,2),"%")

if(result>=40 and(sub1/max_marks_per_subject)*100>=33 and(sub2/max_marks_per_subject)*100>=33 and(sub3/max_marks_per_subject)*100>=33):
    print("result: pass")
else:
    print("result: failed")  
