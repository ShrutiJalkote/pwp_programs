fr=open("sample.txt","r")
fw=open("output.txt","w")
a=[]
a=fr.read()
fw.write(a)
fr.close()
fw.close()
print("file is copied")
