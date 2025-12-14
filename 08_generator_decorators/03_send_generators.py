def chai_customer():
    print("Welcome ! What chai you would like ?")
    order = yield
    while True:
        print(f"Preparing : {order}")
        order =yield


stall = chai_customer()
next(stall) #start generator

stall.send("Masala Chai")
stall.send("Lemon Chai")
stall.send("Ginger Chai")
