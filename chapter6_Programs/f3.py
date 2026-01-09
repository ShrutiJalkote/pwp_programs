f=open("sample2.txt","w")
list1=["this is line-1 in file \n","this is line-2 in file \n","this is line-3 in file \n"]
f.writelines(list1)
f.close()
print("Data Saved..")
