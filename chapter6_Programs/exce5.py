import sys
print("main area starts")
i=0
while i<=1:
    try:
        a=15/i #excep1
        print("Division is",a)
        print("value of b=",b)#excep2
    except(ZeroDivisionError,NameError):
        print("\n",sys.exc_info()[0],"occured and handled")
    i=i+1
print("main area ends")
