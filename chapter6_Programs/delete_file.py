import os
if os.path.exists("manjusha.txt"):
  os.remove("manjusha.txt")
  print("The file is deleted")
else:
  print("The file does not exist")
