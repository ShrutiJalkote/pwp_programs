import sys
class NumberLessThan(Exception):
    def __init__(self):
        print("Exception:Number is less than 5")
    def __del__(self):
        print("scope of exception ends here")
print("main area starts")
print("Enter any number to multiply with 10")
num=int(input())
try:
    if num<5:
        raise NumberLessThan
    mult=10*num
    print("multiplication is:",mult)
except:
    print(sys.exc_info()[0],"occured")
print("main area ends")
    
    
