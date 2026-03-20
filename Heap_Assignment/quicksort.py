import random

def randomized_quicksort(arr):
    # Base case
    if len(arr) <= 1:
        return arr

    # Choose random pivot
    pivot = random.choice(arr)

    # Partition
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    # Recursively sort
    return randomized_quicksort(left) + middle + randomized_quicksort(right)