
"""
Assignment 4: Heap Data Structures
Implementation, Analysis, and Applications
Author: Your Name

Includes:
- Heapsort implementation
- Priority Queue (Min-Heap) implementation
- Benchmark comparison with Python built-in sort
"""

import random
import time
from dataclasses import dataclass
from typing import List

# =====================================================
# PART 1: HEAPSORT IMPLEMENTATION
# =====================================================

def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left

    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def heapsort(arr):
    n = len(arr)

    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # Extract elements
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)

    return arr


# =====================================================
# PART 2: PRIORITY QUEUE (MIN HEAP)
# =====================================================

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
        min_task = self.heap.pop()
        self._heapify_down(0)
        return min_task

    def decrease_key(self, index, new_priority):
        self.heap[index].priority = new_priority
        self._heapify_up(index)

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


# =====================================================
# PART 3: EMPIRICAL BENCHMARK
# =====================================================

def benchmark():
    sizes = [1000, 3000, 5000]
    print("Benchmarking Heapsort vs Python built-in sort\n")

    for size in sizes:
        data = [random.randint(1, 100000) for _ in range(size)]

        start = time.time()
        heapsort(data.copy())
        heap_time = time.time() - start

        start = time.time()
        sorted(data.copy())
        builtin_time = time.time() - start

        print(f"Size: {size}")
        print(f"Heapsort Time: {heap_time:.6f} seconds")
        print(f"Built-in Sort Time: {builtin_time:.6f} seconds")
        print("-" * 40)


if __name__ == "__main__":
    benchmark()
