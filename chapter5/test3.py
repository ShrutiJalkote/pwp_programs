class Test3:
    x=5
    def accept_x(self):
        print("Enter value for x")
        self.x=int(input())
    def show_x(self):
        print("x=",self.x)
    def reset_x(self):
        self.x=5
    
