class const_def_values:
    def __init__(self,a=18,g="Male",d="IT"):
        self.age=a
        self.gender=g
        self.dept=d
    def show_values(self):
        print("age",self.age)
        print("gender",self.gender)
        print("department",self.dept)
s1=const_def_values()
s2=const_def_values(19,"Female","CS")
print("initialized values of first student")
s1.show_values()
print("initialized values of second student")
s2.show_values()
    
