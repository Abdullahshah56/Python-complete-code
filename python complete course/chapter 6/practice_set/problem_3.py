#3. A spam comment is defined as a text containing following keywords:“Make a lot of money”, “buy now”, “subscribe this”,
#  “click this”. Write a program to detect these spams.     

post1 = 'Make a lot of money'
post2 = 'buy now'
post3 = 'subscribe this'
post4 = 'click this'

message = input("Enter your message :")
if(post1 in message) or (post2 in message) or (post3 in message) or (post4 in message):
    print("its a spam !")
else:
    print("not a spam !")    
