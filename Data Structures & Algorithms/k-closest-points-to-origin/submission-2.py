class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        def distance_from_origin(point: List[int]):
            x = point[0]
            y = point[1]

            return math.sqrt(x*x + y*y)

        distances = []
        res = []

        for i in range(len(points)):
            curr_distance = distance_from_origin(points[i])
            if len(distances) < k:
                heapq.heappush(distances, (-curr_distance, i))
            else:
                max_distance, index = distances[0]
                if -curr_distance > max_distance:
                    heapq.heapreplace(distances, (-curr_distance, i)) 
                
        while distances:
            distance, index = heapq.heappop(distances)
            res.append(points[index])
        return res       