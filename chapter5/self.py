class self:
    x=5
    def accept_x(manjusha):
        print("enter value of x")
        manjusha.x=int(input())
    def show_x(manjusha):
        print("x=",manjusha.x)
    def reset_x(manjusha):
        manjusha.x=5
    
s1=self()
print("Accepting ")
s1.accept_x()
s1.show_x()
