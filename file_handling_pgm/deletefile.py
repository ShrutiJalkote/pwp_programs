import os
if os.path.exists("output.txt"):
    os.remove("output.txt")
    print("file deleted")
else:
    print("File does not exists")
