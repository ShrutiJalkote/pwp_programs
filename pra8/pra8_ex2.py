set1={"a","b","c"}
set2={"x","y","z","c"}
res=set1.intersection(set2)
print("Intersection:",res)
res=set1.union(set2)
print("Union:",res)
res=set1.difference(set2)
print("Difference:",res)
res=set1.symmetric_difference(set2)
print("Symmetric Difference:",res)
set1.clear()
print(set1)



