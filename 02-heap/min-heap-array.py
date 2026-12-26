
class MinHeapArray():
    def __init__(self, maxSize=0):
        self.max_size = maxSize
        self.heap = []

    def insertUnsortedArray(self, arr):
        self.heap = arr

    def insert(self, data):
        if len(self.heap) >= self.max_size:
            raise IndexError("Max size full, increase it")

        if not isinstance(data, int):
            raise ValueError("Input only integer")

        if (len(self.heap) == 0):
            return self.heap.append(data)
        else:
            self.heap.append(data)

        current_index = len(self.heap) - 1

        while True:
            if (current_index == 0):
                break
            parent_index = self._parent(current_index)

            if self.heap[parent_index] > self.heap[current_index]:
                self._swap(current_index, parent_index)
                current_index = parent_index
            else:
                break;

    def delete(self, index):
        
        if len(self.heap) == 0:
            raise Exception("no heap to delete")
        
        if index >= len(self.heap) or index < 0:
            raise IndexError("Index out of bound")
        
        leaf_index = len(self.heap) - 1

        self._swap(index, leaf_index)
        self.heap.pop()

        if (index == len(self.heap)):
            return

        current = index
        while current > 0:
            parent_index = self._parent(current)
            if (self.heap[parent_index] > self.heap[current]):
                self._swap(parent_index, current)
                current = parent_index
            else:
                break

        self.heapifyIndex(current)

    def delete_root(self):
        self.delete(0)

    def heapifyIndex(self, index):
        current = index

        while True:
            left_index, right_index = self._left(current), self._right(current)
            
            if (left_index == -1):
                break
            if (right_index == -1):
                if (self.heap[current] > self.heap[left_index]):
                    self._swap(current, left_index)
                else:
                    break
            elif self.heap[left_index] <= self.heap[right_index]:
                if self.heap[current] > self.heap[left_index]:
                    self._swap(current, left_index) 
                    current = left_index
                else:
                    break
            elif self.heap[right_index] < self.heap[left_index]:
                if self.heap[current] > self.heap[right_index]:
                    self._swap(current, right_index) 
                    current = right_index
                else:
                    break
    
    def heapify(self):
        
        current_index = (len(self.heap) // 2) - 1

        while current_index >= 0:
            self.heapifyIndex(current_index)
            current_index -= 1

    def _parent(self, index):
        return (index - 1) // 2

    def _left(self, index):
        idx = (index * 2) + 1
        return idx if idx < len(self.heap) else -1
    
    def _right(self, index):
        idx = (index * 2) + 2
        return idx if idx < len(self.heap) else -1
    
    def _increase_max_size(self, value):
        self.max_size = value if value > self.max_size else self.max_size

    def _swap(self, a, b):
        self.heap[a], self.heap[b] = self.heap[b], self.heap[a]

    def _visualize(self):
        if not self.heap:
            print("Heap is empty")
            return

        levels = (len(self.heap) + 1).bit_length()
        max_width = (2 ** levels) * 4

        index = 0
        level = 0

        while index < len(self.heap):
            nodes_count = 2 ** level
            level_nodes = self.heap[index:index + nodes_count]

            spacing = max_width // (nodes_count + 2)

            print(" " * spacing, end="")

            for node_index, node in enumerate(level_nodes, start=index):
                print(f"{node}|{node_index}".center(spacing * 2), end="")

            print("\n")
            index += nodes_count
            level += 1
        
if __name__ == "__main__":
    
    min_heap_array = MinHeapArray(20)

    # min_heap_array.insert(10)
    # min_heap_array._visualize()

    # min_heap_array.insert(14)
    # min_heap_array._visualize()

    # min_heap_array.insert(7)
    # min_heap_array._visualize()

    # min_heap_array.insert(6)
    # min_heap_array._visualize()

    # min_heap_array.insert(15)
    # min_heap_array._visualize()

    # min_heap_array.insert(18)
    # min_heap_array._visualize()

    # min_heap_array.insert(20)
    # min_heap_array._visualize()

    # min_heap_array.insert(21)
    # min_heap_array._visualize()

    # min_heap_array.delete(1)
    # min_heap_array._visualize()

    min_heap_array.insertUnsortedArray([10, 56, 7, 6, 15, 25, 19, 32, 18, 20, 21])
    min_heap_array._visualize()
    min_heap_array.heapify()
    min_heap_array._visualize()
