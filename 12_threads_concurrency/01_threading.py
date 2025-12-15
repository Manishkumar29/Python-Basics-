import threading 
import time

def take_orders():
    for i in range(1,4):
        print(f"Taking order {i}")
        time.sleep(2)


def brew_chai():
    for i in range(1,4):
        print(f"Brewing chai {i}")
        time.sleep(3)

# creating threads
order_thread =threading.Thread(target=take_orders)
brew_thread =threading.Thread(target=brew_chai)

#start thread
order_thread.start()
brew_thread.start()

#wait for both thread to finish
order_thread.join()
brew_thread.join()

print(f"All orders taken and chai brewed")

