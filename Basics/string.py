print (type('Hi This is a string(str)'));

#String declaration and assignment
first_name = 'Deepak'
last_name = "Singh"

#String concatenation
full_name = first_name + " " + last_name
print(full_name)

print ('abc' * 3); #gives abcabcabc
#print ('abc' * 'xyz'); #gives TypeError as multiply works with int

#print ('abc' + 5); #TypeError as only strings can be concatenated


#Triple quotes for multi-line strings
long_string = '''
WOW
0 0
---
'''
print(long_string)