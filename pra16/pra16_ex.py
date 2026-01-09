n=int(input("Enter the numerator:"))
d=int(input("Enter the denominator:"))
def ZDError(x,y):
    try:
        result=x/y
        print("Result=",result)
    except ZeroDivisionError:
        print("The division by zero operation is not allowed.")
ZDError(n,d)
    
