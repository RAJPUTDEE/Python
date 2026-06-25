# Dictionary 'dict' is an ordered collection of key-value pairs of any data type.
# Dictionaries are defined using curly braces {} with key-value pairs separated by colons.
# Dictonary keys could be string, bool, int, tuple but not list.
# As list can change but all others do not change. List is mutable but string, bool, int and tuple are immutable.
# A key needs to be unique, we can decalre duplicate keys but it overwrites the previous value of the key.


my_dict = {
    'name': 'Deepak',
    'age': 30,
    'hobbies': ['coding', 'gaming', 'traveling'], # hobbies is a list data type but a key in dictionary
    'male': True
}

# Another way to declare a dictionary is using dict() constructor; but not generally used.
# my_dict2 = dict(name='Deepak', age=30, hobbies=['coding', 'gaming', 'traveling']);

print (my_dict['name']); #gives Deepak
print (my_dict['hobbies'][2]); #gives 'traveling'
print (my_dict['age'] + 5); #gives 35
print (my_dict['male']); #gives True

# List of dictionaries
my_list = [{
    'name': 'Deepak',
    'age': 30
},
{
    'name': 'Singh',
    'age': 35
}]

print (my_list[0]['name']); #gives Deepak
print (my_list[1]['age']); #gives 35