class InvalidChaiError(Exception):pass

def bill(flavour,cups):
    menu = {"Masala":20,"ginger":40}
    try:
        if flavour not in menu:
            raise InvalidChaiError("that chai is not available")
        if not isinstance(cups,int):
            raise TypeError("Number of cups must be an integer")
        total = menu[flavour] * cups
        print(f"Your bill for {cups} cups of {flavour} chai rupees : {total}")
    
    except Exception as e:
        print("Error",e)

    finally:
        print("thank you for visiting")


bill("masala",3)
bill("lemon","two")
bill("Masala",3)
