
import random
import time
from deterministic_select import deterministic_select
from randomized_select import randomized_select

def benchmark(func, arr, k):
    start = time.time()
    func(arr.copy(), k)
    return time.time() - start

sizes = [100, 1000, 5000]

for n in sizes:
    arr = [random.randint(1,100000) for _ in range(n)]
    k = n//2

    t1 = benchmark(deterministic_select, arr, k)
    t2 = benchmark(randomized_select, arr, k)

    print(f"Size {n}")
    print("Deterministic:", t1)
    print("Randomized:", t2)
