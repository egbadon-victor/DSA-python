class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        freq = [0] * 26

        for task in tasks:
            i = ord(task) - ord('A')
            freq[i] += 1

        heap = []
        min_time = 0
        
        for i, freq in enumerate(freq):
            if freq == 0:
                continue
            else:
                heapq.heappush(heap, (-freq, i))

        q = deque([])
        while heap or q:
            min_time += 1
            if q and min_time >= q[0][0]:
                t, f, i = q.popleft()
                heapq.heappush(heap, (f,i))
            if heap:
                f,i = heapq.heappop(heap)
                f += 1
                if f <0:
                    q.append((min_time+n+1,f,i))
        
        return min_time

        