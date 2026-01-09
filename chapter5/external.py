class external:
    def sayHello(self):
        print("Hello All")
t1=external()
t2=external()
t1.x=10 #data member externally
print(t1.x)
#print(t2.x)
