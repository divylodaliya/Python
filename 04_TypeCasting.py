# TypesCasting - the conversion of one data type into the other data type is known as type casting or type conversion in python

# Python supports a wide variety of functions or methods like: int(), float(), str(), ord(), hex(), oct(), tuple(), set(), list(), dict(), etc. for the type casting in python

# Two Types of casting - 1)Explicit conversion, 2)Implicit conversion   

# 1)Explicit conversion

# Explicit Type Conversion (Type Casting)
# In explicit conversion, the programmer manually changes the data type.

a = "1"  # String data type
b = "2"  # String data type

print(a + b)  # Output: 12
# Both values are strings, so + performs string concatenation (joining).

# Converting String into Integer
a = int(a)  # Converts string "1" into integer 1
b = int(b)  # Converts string "2" into integer 2

print(a + b)  # Output: 3
# Both values are integers, so + performs mathematical addition.


# 2)Implicit conversion
# Implicit Type Conversion
# Python automatically converts the data type when needed.

x = 7       # Integer data type (int)

y = 3.0     # Floating-point data type (float)

z = x + y   # Python automatically converts int (7) into float (7.0)
            # Then it performs addition: 7.0 + 3.0

print(z)    # Output: 10.0

print(type(z))  # Output: <class 'float'>
# The result is a float because Python converts the integer into a float.