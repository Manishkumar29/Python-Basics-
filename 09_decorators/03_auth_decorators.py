from functools import wraps
def require_admin(func):
    @wraps(func)
    def wrapper(user_role):#def wrapper(*args,**kwargs):
        if user_role != "admin":
            print("Access Denied !, only admin can access")
        else:
            return func(user_role)

        
    return wrapper


@require_admin
def access_tea_inventory(type):
    print("Access granted to tea inventory")


access_tea_inventory("user")
access_tea_inventory("admin")