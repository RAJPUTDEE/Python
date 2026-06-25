# key method returns a list of all the keys in the dictionary.
# values method returns a list of all the values in the dictionary.
# items method returns a list of all the key-value pairs in the dictionary as tuples.
# clear method removes all the key-value pairs from the dictionary.
# copy method returns a copy of the dictionary.
# pop method removes the key-value pair with the specified key from the dictionary and returns the value.
# popitem method removes last key-value pair from the dictionary if key is not specified and returns the tuple.
# update method updates the dictionary with the key-value pairs from another dictionary or iterable of key-value pairs.

my_dict = {
    'name': 'Deepak',
    'age': 30,
    'hobbies': ['coding', 'gaming', 'traveling'],
}

print(my_dict.keys())  # gives dict_keys(['name', 'age', 'hobbies'])
print('height' in my_dict.keys())  # gives False as 'height' is not a key in the dictionary

print(my_dict.values())  # gives dict_values(['Deepak', 30, ['coding', 'gaming', 'traveling']])
print('Deepak' in my_dict.values())  # gives True as 'Deepak' is a value in the dictionary

print(my_dict.items())  # gives dict_items([('name', 'Deepak'), ('age', 30), ('hobbies', ['coding', 'gaming', 'traveling'])])

print(my_dict.pop('age'))  # gives 30 and removes the key-value pair with key 'age' from the dictionary

print(my_dict.popitem())  # gives ('hobbies', ['coding', 'gaming', 'traveling']) and removes the last key-value pair from the dictionary

print(my_dict.update({'age': 35, 'height': 180}))  # updates the dictionary with the key-value pairs from another dictionary

print(my_dict)  # gives {'name': 'Deepak', 'age': 35, 'height': 180}