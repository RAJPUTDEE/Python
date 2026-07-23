# Lambda Functions in Python
# Lambda functions are small anonymous functions defined using the 'lambda' keyword.
# Syntax: lambda arguments: expression
# We can have any number of arguments but only one expression. The expression is evaluated and returned.

# Example 1: Simple lambda function
square = lambda x: x ** 2
print(square(5))  # Output: 25

# Example 2: Lambda function with multiple arguments
add = lambda x, y: x + y
print(add(3, 4))  # Output: 7

# map() and filter() are built-in functions that can be used with lambda functions to perform operations on iterables.
# Example 3: Lambda function used with map()
numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(lambda x: x ** 2, numbers))
print(squared_numbers)  # Output: [1, 4, 9, 16, 25]

# Example 4: Lambda function used with filter()
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  # Output: [2, 4]