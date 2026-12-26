class KthLargest:
    def __trim__(self):
        while len(self.heap) > self.position:
            heapq.heappop(self.heap)

    def __init__(self, k: int, nums: List[int]):
        self.position = k
        self.heap = nums[:]
        heapq.heapify(self.heap)
        self.__trim__()

        

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        self.__trim__()
        return self.heap[0]

        
