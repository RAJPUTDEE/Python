# Unpacking lists
fruits = ['apple', 'banana', 'cherry', 'orange', 'kiwi', 'melon', 'mango']

# It can also be x, y, z, *other, a = ['apple', 'banana', 'cherry', 'orange', 'kiwi', 'melon', 'mango']

x, y, z, *other, a = fruits

print(x) # Output: apple
print(y) # Output: banana
print(z) # Output: cherry
print(other) # Output: ['orange', 'kiwi', 'melon']
print(a) # Output: mango
