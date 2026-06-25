# a loop that collects the squares of the even numbers from 0 to 9 as a single list comprehension?
out = [n*n for n in range(10) if n % 2 == 0]

print(out)  # Output: [0, 4, 16, 36, 64]

dict1 = {n: n*n for n in range(10) if n % 2 == 0}

print(dict1)  # Output: {0: 0, 2: 4, 4: 16, 6: 36, 8: 64}

set1 = {n*n for n in range(10) if n % 2 == 0}
print(set1)  # Output: {0, 4, 16, 36, 64}