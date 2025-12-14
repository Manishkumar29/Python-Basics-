#You're creating a tea menu board.
#Each item must be numbered.
#Task:
# Use enumerate() to print menu items with numbers.

menu =["Green","Ginger","Lemon","Amla"]
for f in menu:
    print((f))


print(list(enumerate(menu)))
print(list(enumerate(menu,start=2)))

for index,item in enumerate(menu):
    print(f"{index} : {item} Tea \n")


for index,item in enumerate(menu,start=1):
    print(f"{index} : {item} Tea")