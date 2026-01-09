dic={1:10,2:8,3:30,4:1,5:40}
lst=list(dic.values())
lst=list(set(lst))
print(lst)
lst.sort(reverse=True)
print(lst)
print("highest 3:",lst[0],lst[1],lst[2])
