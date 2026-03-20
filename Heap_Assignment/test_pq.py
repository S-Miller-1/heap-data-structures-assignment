from priority_queue import PriorityQueue, Task

pq = PriorityQueue()

pq.insert(Task("Task1", 3))
pq.insert(Task("Task2", 5))
pq.insert(Task("Task3", 1))

print("Task order (highest priority first):")
while not pq.is_empty():
    print(pq.extract_max())