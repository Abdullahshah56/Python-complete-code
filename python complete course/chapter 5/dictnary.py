                                                  #chapter 5 Dicitonary and sets

d = {}                    #empty dictniary  

info = {
    "keys":"values",
    "name":"lucifer",
    "age":10,
    "role":"software engineer",
    "languages":"['python','c#']"
}

print(info)
print(type(info))


#dictinoray methods

print(info.items())                                       #print a list of (key,value)tuples
print(info.keys())                                        #print a list containing dictionary's keys
print(info.values())                                      #print a list containing dictionary's values
print(info.get("name"))                                   #print a value on specified key
