# index, in and count are the three methods that reutrns index, bool and count in lists.

li = ['a', 'b', 'c', 'd', 'e'];

# index() takes (value, start, end) and returns the index of first occurrence of value.
print(li.index('e'));  # Output: 4 index of 'e'
new_li = li.index('c'); # new_li = 2
print(new_li)  # Output: 2 index of 'c'

# print(li.index('d', 1, 2))  # Output: error x not in list; as 'd' do not exists btw index 1 and 2
print(li.index('c', 1, 4))  # Output: 2;  index of 'c' between index 1 and 4

# in operator checks for a value in list and returns true and false
new_li = 'c' in li; # new_li = True
print(new_li)  # Output: True
print('c' in li)     # Output: True

# count() method counts occurrences of a value in list and returns the count
new_li = li.count('d'); # new_li = 1
print(new_li)  # Output: 1
print(li.count('a'))  # Output: 1
