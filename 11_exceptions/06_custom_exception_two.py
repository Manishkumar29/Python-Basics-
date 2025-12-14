class OutofIngredientsError(Exception):
    pass

def make_chao(milk,sugar):
    if milk==0 or sugar==0:
        raise OutofIngredientsError("Missing milk or suagr")
    
    print("chai is ready")


make_chao(0,1)
