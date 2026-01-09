import sys
print("main area starts")
try:
#    a=15/0  #zero
    print("Division is:",a)
    print("value of b=",b) #NameError
except ZeroDivisionError:
    print(sys.exc_info()[0],"cannot divide by zero")
except NameError:
    print(sys.exc_info()[0],"No such variable name")
print("main area ends")
    
