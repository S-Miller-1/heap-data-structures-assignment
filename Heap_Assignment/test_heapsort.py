import random
import time
from heapsort import heapsort
from quicksort import randomized_quicksort

def test_sort(func, arr):
    start = time.time()
    func(arr.copy())
    return time.time() - start

sizes = [1000, 5000, 10000]

for size in sizes:
    print(f"\n--- Size: {size} ---")

    random_arr = [random.randint(0, 10000) for _ in range(size)]

    print("Random Input:")
    print("Heapsort:", test_sort(heapsort, random_arr))
    print("Quicksort:", test_sort(randomized_quicksort, random_arr))