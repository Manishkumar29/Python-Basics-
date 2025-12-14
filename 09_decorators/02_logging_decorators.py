from functools import wraps


def log_activity(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        print(f"🚀 calling :{func.__name__}")
        result=func(*args,**kwargs)
        print(f"✅ Finished :{func.__name__}")
        return result
    return wrapper

@log_activity
def brew_chai(type):
    print(f"Brewing {type} Chai")

brew_chai("Masala")

@log_activity
def brew_ch(type,milk="no"):
    print(f"Brewing {type} Chai and milk status {milk}")

brew_ch("Masala")