# convert 100 to string

print (type(str(100))); #gives <class 'str'>

#Convert '100' string to int

print (type(int(str(100)))); #gives <class 'int'>

# Similar to
# a = str(100);
# b = int(a);
# c = type(c);
# print (c); gives <class 'int'>

# Similarly we can convert to float and bool

#Program that gives age
birth_year = input('In which year you were born? ');

age = 2026 - int(birth_year); #converting birth_year to int for calculation

print (f'You are {age} years old');

#If bool(birth_year) then age = 2026 -1/0
#If age = 2026 - birth_year then it is a TypeError