class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        def get_distance_from_origin(point: List[int]):
            x = point[0]
            y = point[1]

            return math.sqrt(x*x + y*y)

        distances = [(get_distance_from_origin(point), i) for i, point in enumerate(points)]

        heapq.heapify(distances)

        res = []

        for i in range(k):
            distance, index = heapq.heappop(distances)
            res.append(points[index])

        return res       