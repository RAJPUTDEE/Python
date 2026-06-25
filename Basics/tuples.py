# Tuples are similar to lists but they are immutable
# Tuples are defined using () brackets with items separated by commas.
# In Tuples we can have duplicate values but they are ordered and immutable.
# In Tuples we cannot add, remove or modify the items in a tuple once it is created. We can only access the items in a tuple using indexing and slicing.

my_tuple = ('a', 'b', 'c', 'd', 'e', 'd', 'x');

print (my_tuple[0]); #gives 'a'
print (my_tuple[-1]); #gives 'x'
print (my_tuple[0:3]); #gives ('a', 'b', 'c')

print ('a' in my_tuple)  # gives True

print (my_tuple.count('d')); #gives 2

print (my_tuple.index('c')); #gives 2

print (len(my_tuple)); #gives 7
