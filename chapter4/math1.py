import math

#Rounds a number up to the nearest integer
print('The Ceiling value of 23.56 are: ' + str(math.ceil(23.56)))

#Rounds a number down to the nearest integer
print('The Floor value of 23.56 are: '+ str(math.floor(23.56)))


x = 10
y = -15

print('The value of x after copying the sign from y is: ' + str(math.copysign(x, y)))


print('Absolute value of -96 and 56 are: ' + str(math.fabs(-96)) + ', ' + str(math.fabs(56)))


my_list = [1,1,1,1,-1,0]
print('Sum of the elements of the list: ' + str(math.fsum(my_list)))


print('The GCD of 24 and 56 : ' + str(math.gcd(24, 56)))


x = float('nan')
if math.isnan(x):
    print('It is not a number')


x = float('inf')
y = 45
if math.isinf(y):
    print('It is Infinity')


fact=math.factorial(5)
print("factorial is",fact)

rem=math.fmod(5,2)
print("remainder is",rem)

    
print(math.isfinite(x)) #x is not a finite number
print(math.isfinite(y)) #y is a finite number

