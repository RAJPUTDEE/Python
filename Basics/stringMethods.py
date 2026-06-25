# Some of the built-in String Methods in Python
greet = 'hello built-in string methods'

print (greet.replace('built-in', 'in-built')); #gives hello in-built string methods
#This will not mutate the original string as strings are immutable in python.
#It will return a new string with the replaced value

print(greet) #gives hello built-in string methods as it was not mutated

print (len(greet)); #gives length of string -> 27

print (greet.upper()); #gives string in upper case -> HELLO BUILT-IN STRING METHODS

print (greet.lower()); #gives string in lower case -> hello built-in string methods

print (greet.capitalize()); #gives string with first letter capitalized -> Hello built-in string methods)

print (greet.find('methods')); #gives index of first occurrence of substring -> 18