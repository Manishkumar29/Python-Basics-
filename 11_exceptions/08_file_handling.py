file = open("order.txt","w")
try:

    file.write("Masala chai - 2 cups")
finally:
    file.close()


with open("orders.txt","w") as newfile:
    newfile.write("This is new file using with")
