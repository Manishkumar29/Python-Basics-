def get_chai_gen():
    yield "Lemon Tea"
    yield "Elaichi Tea"
    yield "Ginger Tea"
    yield "Ginger Tea"

chai= get_chai_gen()
print(next(chai))
print(next(chai))
print(next(chai))
print(next(chai))
print(next(chai))