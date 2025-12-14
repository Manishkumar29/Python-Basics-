def process_order(item,quantity):
    try:
        price = {"masala":20}[item]
        cost = price * quantity
        print(f"total cost is {cost}")

    except KeyError:
        print(" sorry that option is not in menu")

    except TypeError:
        print("quantity must be in number")


process_order("giner",2)
process_order("masala",5)
process_order("masala","two")

