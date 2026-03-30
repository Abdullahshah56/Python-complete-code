# 3. Write a program to generate multiplication tables from 2 to 10 and write it to the 
# different files. Place these files in a folder for a 13 – year old. 

import os

# Step 1: Create folder
folder_name = "MultiplicationTables"

if not os.path.exists(folder_name):
    os.mkdir(folder_name)

# Step 2: Generate and save tables from 2 to 20
for number in range(2, 11):
    file_name = f"table-of-{number}.txt"
    file_path = os.path.join(folder_name, file_name)
    
    with open(file_path, "w") as file:
        file.write(f"Multiplication Table of {number}\n")
        file.write("-" * 30 + "\n")
        
        for i in range(1, 11):
            result = number * i
            file.write(f"{number} x {i} = {result}\n")

print("All multiplication tables saved in 'MultiplicationTables' folder.")
