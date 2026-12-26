class KthLargest:
    def _trim(self):
        while len(self.heap) > self.position:
            heapq.heappop(self.heap)

    def __init__(self, k: int, nums: List[int]):
        self.position = k
        self.heap = nums[:]
        heapq.heapify(self.heap)
        self._trim()

        

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        self._trim()
        return self.heap[0]

        
