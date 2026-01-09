class single:
    attr_1=10
    def method1(self):
        print("hello from method1 of class single")
class derived(single):
    attr_2=20
    def method2(self):
        print("hello from method2 of class derived")
d=derived()
d.method1()
d.method2()
print("value of attr1",d.attr_1)
print("value of attr2",d.attr_2)
    
