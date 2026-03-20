class Task:
    def __init__(self, task_id, priority):
        self.task_id = task_id
        self.priority = priority

    def __repr__(self):
        return f"{self.task_id}:{self.priority}"


class PriorityQueue:
    def __init__(self):
        self.heap = []

    def insert(self, task):
        self.heap.append(task)
        self._heapify_up(len(self.heap) - 1)

    def extract_max(self):
        if not self.heap:
            return None

        root = self.heap[0]
        last = self.heap.pop()

        if self.heap:
            self.heap[0] = last
            self._heapify_down(0)

        return root

    def _heapify_up(self, i):
        parent = (i - 1) // 2
        if i > 0 and self.heap[i].priority > self.heap[parent].priority:
            self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
            self._heapify_up(parent)

    def _heapify_down(self, i):
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < len(self.heap) and self.heap[left].priority > self.heap[largest].priority:
            largest = left

        if right < len(self.heap) and self.heap[right].priority > self.heap[largest].priority:
            largest = right

        if largest != i:
            self.heap[i], self.heap[largest] = self.heap[largest], self.heap[i]
            self._heapify_down(largest)

    def is_empty(self):
        return len(self.heap) == 0

    def increase_key(self, task_id, new_priority):
    for i in range(len(self.heap)):
        if self.heap[i].task_id == task_id:
            if new_priority < self.heap[i].priority:
                return False
            self.heap[i].priority = new_priority
            self._heapify_up(i)
            return True
    return False
