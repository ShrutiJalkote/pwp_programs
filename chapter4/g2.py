x = "awesome" #global

def myfunc():
  x = "fantastic" #local
  print("Python is " + x + " inside function")

myfunc()

print("Python is " + x + " outside function")
