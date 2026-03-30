#2. Write a python program using function to convert Celsius to Fahrenheit. 

def cel_to_far(celcious):
    fahrenheit = (celcious * 9/5)+32
    return fahrenheit
 
celcious = float(input("Enter celcious :"))
print(f"{celcious} °C = {cel_to_far(celcious)} °F")


# ican call funcyion any time multiple time
celcious = float(input("Enter celcious :"))
print(f"{celcious} °C = {cel_to_far(celcious)} °F")