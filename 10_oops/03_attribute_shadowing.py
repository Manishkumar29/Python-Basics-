class Chai:
    temperature ="Hot"
    strength="Strong"

cutting= Chai()
print(cutting.temperature)
cutting.temperature = "Mild"
cutting.cup ="Small"
print(cutting.temperature)

del cutting.temperature
del cutting.cup
print(cutting.temperature)
print(cutting.cup)
    