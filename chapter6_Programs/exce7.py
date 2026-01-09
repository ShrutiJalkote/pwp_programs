import sys
print("main area starts")
try:
    a=15/2
except ZeroDivisionError:
    print("zero division occured")
finally:
    print("finally block")
print("main area ends")
