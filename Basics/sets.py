# Sets are unordered collections of unique elements.
# They are mutable, meaning you can add or remove elements from a set after its creation.
# Sets are useful for operations like membership testing, eliminating duplicate entries, and performing mathematical set operations like union, intersection, and difference.

my_set = {1, 2, 3, 4, 5, 5, 4}  # Duplicate values will be ignored
print(my_set)  # Output: {1, 2, 3, 4, 5}
# print(my_set[1])  # This will raise an error because sets do not support indexing

my_list = [1, 2, 2, 3, 4, 4, 5]
my_set_from_list = set(my_list)  # Convert list to set by removing duplicates
print(my_set_from_list)  # Output: {1, 2, 3, 4, 5}

# As it is unordered, the elements in a set do not have a specific order, and you cannot access them using an index.
print(3 in my_set)  # Output: True
# print(my_set[0])  # This will raise an error because sets do not support indexing

# Adding elements to a set
my_set.add(6)
my_set.add(3)  # Adding an existing element does nothing
print(my_set)  # Output: {1, 2, 3, 4, 5, 6}

# Removing elements from a set
my_set.remove(2)  # Raises KeyError if the element is not found
print(my_set)  # Output: {1, 3, 4, 5, 6}

# Copying a set
my_set_copy = my_set.copy()
print(my_set_copy)  # Output: {1, 3, 4, 5, 6}

# Clearing a set
my_set.clear()
print(my_set)  # Output: set()
