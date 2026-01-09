fr=open("s2.txt","r")
fw=open("s1.txt","a")
a=[]
a=fr.read()
fw.write(a)
fr.close()
fw.close()
print("File is Copied")
