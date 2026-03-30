                                        ## CHAPTER 3 – STRINGS 


# We can primarily write a string in these three ways.

str_1 = 'Lucifer'
str_2 = "software engineer"
str_3 = """"python"""
print(str_1)
print(type(str_1))


## string slicing

print(str_1[0])                             #print value which is on 0 index.   L
print(str_1[0 : 4])                         #print value from 0 index included to index 4 which is not included. luci
print(str_1[0:])                            #print vlaue from 0 to length of string  
print(str_1[ : 6])                          #print value from index to  index 6 in which index 6 is not included.  Lucife
print(str_1[-1])                            #print value on last index its negitive indicing. r
print(str_1[:-1])                           #print value from last index which is not include to first.  Lucife


## slicing with a skip value

print(str_1[0 : 5 : 3])
