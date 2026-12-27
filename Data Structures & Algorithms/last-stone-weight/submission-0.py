class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        if not stones:
            return 0

        heap = [-stone for stone in stones]
        heapq.heapify(heap)

        while len(heap) > 1:
            y = -heapq.heappop(heap)
            x = -heapq.heappop(heap)

            if x == y:
                continue
            else:
                heapq.heappush(heap, -y+x)
        
        if not heap:
            return 0
        return -heap[0]

        