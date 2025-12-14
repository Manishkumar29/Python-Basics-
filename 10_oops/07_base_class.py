class chai:
    def __init__(self,type_,strength): 
        self.type=type_
        self.strength=strength


# class GingerChai(Chai):
#     def __init__(self,type_,strength,spice_level):# code duplication
#         
           # self.type=type_
        #self.strength=strength
#         self.spice_level =spice_level


# class GingerChai(Chai):
#     def __init__(self,type_,strength,spice_level):# explicit call
#         Chai.__init__(self,type_,strength)
#         self.spice_level =spice_level


class GingerChai(chai):
   def __init__(self,type_,strength,spice_level):
       super().__init__(type_,strength) #super method
       self.spice_level =spice_level
       
       