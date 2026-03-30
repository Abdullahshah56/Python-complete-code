
#7. Write a program to find out whether a given post is talking about “peter” or not.

post = input("Enter post : ")

if "peter".capitalize() in post.capitalize():
    print(True,"=", post)
else:
    print(False,"=", post)    


