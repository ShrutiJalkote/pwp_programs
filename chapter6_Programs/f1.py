f=open("sample.txt","r")
print("file is opened successfully")
print("content of file are:\n",f.read())

print("file is opened in:",f.mode)

print("file name is:",f.name)

print("is file connected",f.isatty())

print("Is file closed?:",f.closed)

f.close()
print("Is file closed now?:",f.closed)
