class student1:

    def assign_values(self,a,g):
        self.age=a
        self.gender=g
    def show_values(self):
        print("Age",self.age)
        print("gender",self.gender)
s1=student1()
s2=student1()
s1.assign_values(18,"male")
s2.assign_values(20,"female")
print("showing values for first student")
s1.show_values()
print("showing values for second student")
s2.show_values()
