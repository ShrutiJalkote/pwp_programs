import sys
print("main area starts")
try:
    print("Try block starts")
    raise NameError("Hi there")
except NameError:
    print(sys.exc_info()[0],"occurred")
print("main area ends")
