chai_menu = {"masala":30,"lemon":20}

try:

    chai_menu["lelo"]


except KeyError:
    print("the key you are looking for doesnt exist")
