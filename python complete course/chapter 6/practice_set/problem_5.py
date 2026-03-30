#5. Write a program which finds out whether a given name is present in a list or not. 

name_list = ['James','Oliver','William','Henry','Lucas']
name = input("Enter name to check : ")

if name.capitalize() in name_list:
    print(True)
else:
    print(False)    
