d1={1:10,2:20,3:30}
for x, y in d1.items():
    asc=sorted(d1.items())
    print("Ascending=",asc)
dec=sorted(d1.items(),reverse=True)
print("Descending=",dec)


