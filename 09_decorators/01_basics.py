from functools import wraps

def my_decorator(func):
    @wraps(func)
    def wrapper():
        
        print("Before function runs")
        func()
        print("After function runs")
    return wrapper

@my_decorator
def greet():
    print("Hello My name is MK")

greet()
print(greet.__name__)

print(greet.__name__)