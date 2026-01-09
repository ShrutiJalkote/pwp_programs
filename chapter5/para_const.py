class para_const:
    def __init__(self,a,g,d): #parametrized const
        self.age=a
        self.gender=g
        self.dept=d
    def show_values(self):
        print("age",self.age)
        print("gender",self.gender)
        print("department",self.dept)
s1=para_const(18,"Male","IT")
s2=para_const(19,"Female","CS")
print("initialized values of first student")
s1.show_values()
print("initialized values of second student")
s2.show_values()
    
