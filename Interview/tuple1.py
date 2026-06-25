# Example showing tuple with a list can be changed as list is mutable but tuple is immutable.

t=(1,[2]); 

print(t); #gives (1, [2])

t[1].extend([3, 30])

print(t); #gives (1, [2, 3, 30]) as list is mutable but tuple is immutable.