class method_overriding:
    def sayHello(self):
        print("hello from base class")
class B(method_overriding):
    def sayHello(self):
        #method_overriding.sayHello(self)
        print("hello from derived class")

b1=B()
b1.sayHello()
    
