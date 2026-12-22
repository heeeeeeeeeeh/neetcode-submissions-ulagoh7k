class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for x, y in points:
            dist = math.sqrt(x**2 + y**2)
            heapq.heappush_max(heap, (dist, [x, y]))
        
        while len(heap) > k:
            heapq.heappop_max(heap)
        return [point for dist, point in heap]