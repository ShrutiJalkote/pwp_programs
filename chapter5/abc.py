# abstract class  

from abc import ABC  

class Polygon(ABC):
    def sides(self):
        pass  

class Pentagon(Polygon):
    def sides(self):
        print("Pentagon has 5 sides")   
class Hexagon(Polygon):
    def sides(self):
        print("Hexagon has 6 sides")   
# Driver code   
p = Pentagon()   
p.sides()   
 
k = Hexagon()   
k.sides()   
