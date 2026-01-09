fr=open("s2.txt","r")
fw=open("s3.txt","w")
a=[]
a=fr.read()
fw.write(a)
fr.close()
fw.close()
print("File is Copied")
