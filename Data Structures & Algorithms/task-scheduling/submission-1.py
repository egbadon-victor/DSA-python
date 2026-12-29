class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        freq = [0] * 26

        for task in tasks:
            i = ord(task) - ord('A')
            freq[i] += 1

        heap = []
        min_time = 0
        
        for f in freq:
            if f == 0:
                continue
            else:
                heapq.heappush(heap, -f)

        q = deque([])
        while heap or q:
            min_time += 1
            if q and min_time >= q[0][0]:
                t, f= q.popleft()
                heapq.heappush(heap, f)
            if heap:
                f = heapq.heappop(heap)
                f += 1
                if f <0:
                    q.append((min_time+n+1,f))
        
        return min_time

        