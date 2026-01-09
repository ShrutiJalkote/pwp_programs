from decimal import Decimal #importing Decimal class from decimal module
i = 8
j = 9
k = i / j
print(k,type(k))
d=Decimal(i)/Decimal(j)
print(d,type(d))


#The exp() function – Exponent calculation
'''
The "compare" method in the decimal module allows you to compare two
decimal-type objects.
Depending on the numbers being compared, a value of 0, 1, or -1 will be returned
'''


'''
A round() function returns a floating point number with the
specified number of decimals as a rounded version of the original number.
'''
