# get method handles the key error and returns None if key is not found in dictionary.
my_dict = {
    'name': 'Deepak',
    'age': 30,
    'hobbies': ['coding', 'gaming', 'traveling'],
    'male': True
}

print(my_dict.get('name'))  # gives Deepak
print(my_dict.get('height'))  # gives None

print(my_dict.get('height', 170))  # sets default value 170 if key does'nt exists and gives 170
# but if key 'height' exists then it will return the value of key 'height' instead of default value 170
