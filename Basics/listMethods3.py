# sort(), reverse() methods in lists.
# Also we will compare sort vs sorted() an in-built function in python.
# Reversing using slicing
# join operator to join list of strings into a single string with a separator.

li = ['a', 'b', 'c', 'd', 'e', 'd', 'x'];

# sort() method sorts the list in place and returns None
li.sort(); # gives ['a', 'b', 'c', 'd', 'd', 'e', 'x']
print(li);

# reverse() method reverses the list in place and returns None
li.reverse(); # gives ['x', 'd', 'e', 'd', 'c', 'b', 'a'] if its not sorted before
print(li);

# sorted() in-built function sorts the list and returns a new sorted list without changing original list.
new_li = sorted(li); # gives ['a', 'b', 'c', 'd', 'd', 'e', 'x']
print(new_li); # li remains unchanged as ['a', 'b', 'c', 'd', 'd', 'e', 'x']
print(li); # gives ['a', 'b', 'c', 'd', 'd', 'e', 'x']

# Reverse a list using slicing, slicing do not modify the original list
new_li = li[::-1]; # gives ['x', 'd', 'e', 'd', 'c', 'b', 'a'] to new_li
print(new_li); # gives reversed list
print(li); # gives original list as slicing do not modify the original list

# join operator to join list of strings into a single string with a separator.
my_list = ['hi', 'this', 'is', 'a', 'list', 'of', 'strings'];
new_string = '@'.join(my_list); # gives 'hi@this@is@a@list@of@strings'
print(new_string); # gives 'hi@this@is@a@list@of@strings'

