# Methods to add something to the lists.

li = [1,2,3,4,5];

# append() adds a new value to the end of the list but do not return anything
# meaning new_li = li.append(25) will return new_li None
li.append(25); # [1,2,3,4,5,25]

print (li);

# insert() takes (index, value) but do not return anything
li.insert(3, 40); #[1,2,3,40,4,5,25]
print (li);

# extend([]) can take single or multiple values and inserts them at the end of the list
# extend has special use case in iterables as we use it to iterate values and functions
li.extend([45, 50]); #[1,2,3,40,4,5,25,45,50]
print (li);

# Methods to Remove 
# remove() takes the value that needs to be removed
li.remove(40); # removes the first occurrence of the value
print (li);

# pop() is the only function which writtens the value of what it has removed
# pop() takes the index that needs to be removed but returns the value of the index which was removed.
li.pop(6); # removes 25 from the list and returns the same

# new_li = li.pop(6); here new_li will be 25

print (li);

# clear() to clear the list returns none
li.clear(); # gives [] only
print (li);