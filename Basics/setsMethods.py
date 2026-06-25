# Some of the methods available for sets in python
# differene and difference_update methods in sets
my_set1 = {1, 2, 3, 4, 5}
my_set2 = {4, 5, 6, 7, 8}
print(my_set1.difference(my_set2))  # Output: {1, 2, 3}
print(my_set1)  # Output: {1, 2, 3, 4, 5} - my_set1 remains unchanged

# difference_update method
print(my_set1.difference_update(my_set2))  # Output: None; but it updates my_set1 in place
print(my_set1)  # Output: {1, 2, 3}

# discard method removes an element from the set if it is present, otherwise does nothing
my_set1.discard(2) # removes 2 if it is present in the set
print(my_set1)  # Output: {1, 3, 4, 5} - 2 is removed from the set

# intersection and intersection_update methods in sets
print(my_set1.intersection(my_set2))  # Output: {4, 5} - returns common elements
print(my_set1)  # similarly intersection_update method updates the set in place

# isdisjoint method checks if two sets have no elements in common
print(my_set1.isdisjoint(my_set2))  # Output: False - as they have common elements (4 and 5)

# issubset and issuperset methods check if one set is a subset or superset of another
print(my_set1.issubset(my_set2))  # Output: False - my_set1 is not a subset of my_set2

print(my_set1.issuperset(my_set2))  # Output: False - my_set1 is not a superset of my_set2

# union method combines two sets
print(my_set1.union(my_set2))  # Output: {1, 2, 3, 4, 5, 6, 7, 8} - returns a new set with all unique elements from both sets

