menu=[
    "Green Tea",
    "Lemon Tea",
    "Ginger Tea",
    "Garlic Tea",
    "Amla tea"
]

iced_tea=[tea for tea in menu if "Amla" in tea]
print(iced_tea)

iced_tea=[tea for tea in menu if len(tea) > 5]
print(iced_tea)