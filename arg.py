import sys

name = input("What is your name? ")
print("Hello", name)

print("The command line arguments are:")
for arg in sys.argv:
    print(arg)


import os
print("The current working directory is:", os.getcwd())


print(12 or 34)
print( 12 and 23)
print( 32 << 23)
print( 32 >> 23)

print( 12 | 23)
print( 12 & 23)
print( 12 ^ 23)