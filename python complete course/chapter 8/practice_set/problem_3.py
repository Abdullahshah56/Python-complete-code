#3. How do you prevent a python print() function to print a new line at the end.

def per(a,b,c):
    avg = (a+b+c)/300*100 
    return avg
 
print(per(50,90,100),"%",end="")                  #end="" prevent new line at the end 
print("  percentage ")    