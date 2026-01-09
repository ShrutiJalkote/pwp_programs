import sys
print("main area starts")
try:
    a=15/0
except :  #generic exception
    print("exception",sys.exc_info()[0],"occured")
else:
    print("no exception occured")
print("main area ends")
