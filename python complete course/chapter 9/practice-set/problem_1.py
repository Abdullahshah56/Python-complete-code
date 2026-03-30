#1. Write a program to read the text from a given file ‘poems.txt’ and find out 
# whether it contains the word ‘twinkle’. 

fil =open("poem.txt","r")                       ##open fil in read form
text = fil.read()                              ## read content
print(text)                                    ##print content
fil.close                                     ##close file


   
if ("Twinkle" in text):                     ##check twinkle in text
    print("yes, twinkle word in poem.txt")
else:
    print("No, twinkle word in poem.txt")    