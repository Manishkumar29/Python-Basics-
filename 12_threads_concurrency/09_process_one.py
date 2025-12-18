import threading
import time


def cpu_heavy():
    print(f"Crunching heavy numbers")
    total = 0
    for _ in range(10**8):
        total += 1
    print("Done")

start= time.time()

threads=[ threading.Thread(target=cpu_heavy) for _ in range(2)]

[t.start() for t in threads]
[t.join() for t in threads]


end = time.time()
print(f"time taken {end -start:.2f} seconds")