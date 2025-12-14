def local_chai():
    yield "Lemon Tea"
    yield "Ginger Tea"

def imported_chai():
    yield "Espanico"
    yield "Ohh lala"


def full_menu():
    yield from local_chai()
    yield from imported_chai()

for _ in full_menu():
    print(f"Menu {_}")


def chai_stall():
    try:
        while True:
            order = yield "Waiting for chai order"
    except:
        print("Stall cloased, No more chai")


stall = chai_stall()
print(next(stall))

stall.close() #close stall