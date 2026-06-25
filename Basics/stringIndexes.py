# String Indexes starts from 0 and goes till n-1
# String Indexes can be accessed using [] operator
name = 'Deepak';
    #   012345
print(name[0]);  # Output: D or [-6]
print(name[1]);  # Output: e or [-5]
print(name[2]);  # Output: e or [-4]
print(name[3]);  # Output: p or [-3]
print(name[4]);  # Output: a or [-2]
print(name[5]);  # Output: k or [-1]

#Getting index of a character in string using index() method
print(name.index('e'));  # Output: 1, only first occurance of e

# In [] operator [start:stop:stepover] can be used to slice the string
print(name[1:4]);  # Output: eep 'a' is fourth but there it stops
print(name[1:4:2]);  # Output: ep, hops over 1 character
print (name[:-10:-1]);
print (name[:4:-1]); # Error

# Missing cases
print (name[:4]); #Stops at 4th index; by default starts from beginning
print (name[2:]); #Starts from 2nd index; starts at 2 goes till end
print (name[::2]); #Starts from beginning goes till end and hops over 1 character

#To reverse a string we can use [::-1]
print(name[::-1]); # Output: kapeeD
