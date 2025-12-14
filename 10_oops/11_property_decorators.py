class TeaLeaf:
    def __init__(self,age):
        self._age = age


    @property # getter
    def age(self):
        return self._age + 2
    
    @age.setter
    def age(self,age):
        if 1 <= age <= 5:
            self._age = age
        
        else:
            raise ValueError("Tea leaf age must be between 1and 5")
        


    
leaf = TeaLeaf(2)
print(leaf.age)
leaf.age =4
print(leaf.age)

leaf.age =5
print(leaf.age)