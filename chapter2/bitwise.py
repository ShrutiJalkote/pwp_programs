# assignment operators
x = 12 # (00001100)
y = 6  # (00000110)

# The bin() function is used to print in binary format.

print ('x =', x ,' and y =',y)
# and operator
print ('x & y is equal to', bin(x & y))
# or operator
print ('x | y is equal to', bin(x | y))
# xor operator 
print ('x ^ y is equal to', bin(x ^ y))
# shift left operator
print ('x << y is equal to', bin(x << y))
# shift right operator
print ('x >> y is equal to', bin(x >> y))
# not operator
print ('~ x is equal to', bin(~ x ))
