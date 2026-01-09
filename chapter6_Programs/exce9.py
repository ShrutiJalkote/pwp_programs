class MyError(Exception):
    pass
print("main area starts")
print("Enter any number to multiply with 10")
num=int(input())
try:
    if num<5:
        raise MyError
    mult=10*num
    print("multiplication is:",mult)
except MyError:
    print(" Number is less than 5 occured")
print("main area ends")
    
    
