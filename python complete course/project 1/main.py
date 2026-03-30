## snack water gun gamme 

'''
1 for snack
-1 for water
0 for gun
'''

import random

computer =random.choice([1,-1,0])
yourstr = input("enter your choice :")
mydict = {"s":1,"w":-1,"g":0}
reversdict = {1:"s",-1:"w",0:"g"}
you = mydict[yourstr]

#now we have two numbers (variables) you and computer

print(f"computer chose {reversdict[computer]}\nyou chose {reversdict[you]}")

if (computer == you ):
    print("its draw !")
else:
    if(computer == -1 and you == 1):
        print("you win !!")
    elif(computer == -1 and you == 0):
        print("you lose !!")
    elif(computer == 1 and you == -1):
        print("you win !!")
    elif(computer == 1 and you == 0):
        print("you win !!")
    elif(computer == 0 and you == -1):
        print("you win !!")
    elif(computer == 0 and you == 1):
        print("you lose !!")          
    else:
        print("somethhings went wrong ?")              