class PrivateClass:  
   __privateCount = 0  
   def count(self):  
      self.__privateCount += 1  
      print(self.__privateCount)  
counter = PrivateClass()  
counter.count()  
counter.count()  
print(counter.__privateCount)
#print(counter._PrivateClass__privateCount) #indirect way of accessing private var.
