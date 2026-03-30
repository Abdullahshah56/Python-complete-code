#9. Can you change the values inside a list which is contained in set S? 

s = {8, 7, 12, "Harry", [1,2]} 
s[4][0] = 9

#No, you cannot change values inside a list that's inside a set — because you can't put a list inside a set at all.
#Sets in Python can only contain hashable (immutable) items.
#Lists are mutable, so they are not hashable.