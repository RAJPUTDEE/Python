# Explaining math and some inbuilt functions
import math;

print (math.sqrt(16));
print (math.pow(2, 3)); #gives power of 2
print (math.pi); #gives the value of pi

print (math.fabs(-5.074)); #gives positive always float
print (math.fabs(-5)); #gives positive always float

#Built in Python abs function
print (abs(-5)); #gives positive int
print (abs(-5.074)); #gives positive float

print (math.ceil(2.3)); #rounds up to nearest -> 3
print (math.floor(2.3)); #rounds down to nearest -> 2

print (math.factorial(5)); #gives factorial of 5 -> 120

print (math.isqrt(16)); #gives integer square root of 16 -> 4
print (math.isqrt(math.floor(144.35))); #gives integer square root of 144 -> 12

#built in round and pow functions
print (round(2.3456, 2)); #rounds to 2 decimal places -> 2.35
print (pow(2, 3)); #gives power of 2 -> 8
