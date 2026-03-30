


# sets

empty_set = set()                                     #empty set
print(type(empty_set))                                #print type 

set_1 = {3,1,5,9,7,5,1}
set_2 = {2,8,9,6,2,1}
print(set_1)
print(type(set_1))
set_1.add(11)
print(set_1)


# set operations 

print(set_1.union(set_2))                                 #print union of both sets
print(set_1.intersection(set_2))                          #print common in both sets
print(set_1 - set_2)                                      #print element that is in set_1 but not in set_2
print({5,7}.issubset(set_1))                              #print true if it is subset of set_1

set_2.remove(2)                                           #remove 2 from set_1
print(set_2)

print(set_1.pop())                                #Removes an arbitrary element from the set and return the element removed

