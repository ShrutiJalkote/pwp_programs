class object:
    x=5
    y=10
    def sayHello(self):
        print("hello from class object")
        print("x=",self.x)
    def sayHi(self):
        print("Hi from class object")
        print("y=",self.y)
t=object()
t.sayHello()
t.sayHi()
