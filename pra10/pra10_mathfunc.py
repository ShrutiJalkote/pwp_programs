import math

#math.ceil()
print("ceil():",str(math.ceil(27.89)))

#math.floor()
print("floor():",str(math.floor(27.89)))

#math.copysign()
x=10
y=-7
print("copysign():",str(math.copysign(x,y)))

#math.fabs()
print("fabs():",str(math.fabs(-97)))

#math.fsum()
myList=[1,3,2,-1,0]
print("fsum():",str(math.fsum(myList)))

#math.gcd()
print("gcd():",str(math.gcd(48,84)))

#math.isnan()
x=float('nan')
if math.isnan(x):
    print("isnan():", x ," Not a number")

#math.isinf()
x=float('inf')
y=50
if math.isinf(x):
    print("isinf():",x," It is infinity")

#math.factorial()
print("factorial():",math.factorial(5))

#math.fmod()
print("fmod():",math.fmod(5,2))

#math.isfinite()
print("isfinite();",math.isfinite(45))

#math.pow()
print("pow():",str(math.pow(5,2)))

#math.sqrt()
print("sqrt():",str(math.sqrt(16)))

#math.exp()
print("exp():",str(math.exp(5)))

#math.log()
print("log():",str(math.log(626,5)))
print("log2():",str(math.log2(1024)))
print("log10():",str(math.log10(1024)))

#math.sin()
print("sin():",str(math.sin(math.radians(90))))

#math.cos()
print("cos():",str(math.cos(0)))

#math.tan()
print("tan():",str(math.tan(math.radians(45))))

#math.degrees
print("degrees():",str(math.degrees(math.asin(1))))





    
