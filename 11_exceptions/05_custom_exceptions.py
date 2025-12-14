def brew_chai(flavour):
    if flavour not in ["masala","ginger","coffee"]:
        raise ValueError("unsuppported chai flavour")
    
    print(f"brewing {flavour} chai..")


#brew_chai("lemon")
brew_chai("masala")
brew_chai("lemon")