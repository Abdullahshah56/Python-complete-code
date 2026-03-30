#6. Write a python function which converts inches to cms. 

def inc_to_cm(inch):
    return inch * 2.54

inch_value = int(input("Enter inch :"))
cm_value =inc_to_cm(inch_value)
print(f"{inch_value} inch = {cm_value} cm ")