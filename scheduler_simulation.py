
from dataclasses import dataclass
from typing import List

@dataclass
class Task:
    task_id: int
    priority: int
    arrival_time: int
    deadline: int

class PriorityQueue:
    def __init__(self):
        self.heap: List[Task] = []

    def is_empty(self):
        return len(self.heap) == 0

    def insert(self, task: Task):
        self.heap.append(task)
        self._heapify_up(len(self.heap) - 1)

    def extract_min(self):
        if self.is_empty():
            return None
        self.heap[0], self.heap[-1] = self.heap[-1], self.heap[0]
        task = self.heap.pop()
        self._heapify_down(0)
        return task

    def _heapify_up(self, index):
        parent = (index - 1) // 2
        if index > 0 and self.heap[index].priority < self.heap[parent].priority:
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            self._heapify_up(parent)

    def _heapify_down(self, index):
        smallest = index
        left = 2 * index + 1
        right = 2 * index + 2

        if left < len(self.heap) and self.heap[left].priority < self.heap[smallest].priority:
            smallest = left
        if right < len(self.heap) and self.heap[right].priority < self.heap[smallest].priority:
            smallest = right

        if smallest != index:
            self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]
            self._heapify_down(smallest)

# =============================
# Scheduler Simulation
# =============================

if __name__ == "__main__":
    pq = PriorityQueue()

    tasks = [
        Task(1, 3, 0, 10),
        Task(2, 1, 1, 5),
        Task(3, 2, 2, 8),
        Task(4, 5, 3, 15),
    ]

    for task in tasks:
        pq.insert(task)

    print("Task Execution Order (by priority):")
    while not pq.is_empty():
        task = pq.extract_min()
        print(f"Task ID: {task.task_id}, Priority: {task.priority}")
