d1=[{"V":"S001"},{"V":"S002"},{"VI":"S001"},{"VI":"S005"},{"VII":"S005"},{"V":"S009"},{"VIII":"S007"}]
unique_value= set()
for i in d1:
        for j in i.values():
            unique_value.add(j)
print("Unique Values:",unique_value)


