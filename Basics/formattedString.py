name = 'Deepak';
age = 30;

#print ('Hello ' + name + ' you are ' + age + ' years old');
#gives TypreError as age is int and cannot be concatenated with string

print ('Hello ' + name + ' you are ' + str(age) + ' years old');
#gives Hello Deepak you are 30 years old as age converted to string

#To deal with such cases we can use formatted strings
print (f'Hello {name} you are {age} years old');

#Some old python codes use .format() method for formatted strings
#1
print ('Hello {} you are {} years old'.format(name, age));

#2
print ('Hello {1} you are {0} years old'.format(name, age));#prints age then name

#3
print ('Hello {name} you are {age} years old'.format(name='deepak', age=50));

#4 Initiaze a new variable and use it in .format() method
print ('Hello {new_name} you are {new_age} years old'.format(new_name='Rajput', new_age=40));
