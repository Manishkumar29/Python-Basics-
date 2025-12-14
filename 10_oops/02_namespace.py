class Chai:
    origin ="India"


print(Chai.origin)

Chai.is_hot = True
print(Chai.is_hot)


#creating objects from class Chai
masala = Chai()
print(f"Masal {masala.origin}")
print(f"Masal {masala.is_hot}")