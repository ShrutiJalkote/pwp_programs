class const_over:
    def __init__(self):
        self.age=18
        self.gender="Male"
        self.dept="IT"
    def __init__(self,a,g,d):
        self.age=a
        self.gender=g
        self.dept=d
    def show_values(self):
        print("age",self.age)
        print("gender",self.gender)
        print("department",self.dept)
s1=const_over()
s2=const_over(19,"Female","CS")
print("initialized values of first student")
s1.show_values()
print("initialized values of second student")
s2.show_values()
    
