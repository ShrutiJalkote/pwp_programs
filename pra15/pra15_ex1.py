class Employee:
    def read_data(self):
        self.n=str(input("Enter name:"))
        self.d=str(input("Enter Department:"))
        self.s=float(input("Enter Salary:"))
    def print_data(self):
        print("Name=",self.n)
        print("Department=",self.d)
        print("Salary=",self.s)
e=Employee()
e.read_data()
e.print_data()
