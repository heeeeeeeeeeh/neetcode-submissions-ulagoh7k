class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)

        while len(stones) > 1:
            stone1 = heapq.heappop_max(stones)
            stone2 = heapq.heappop_max(stones)
            print(f"breaking stones {stone1} and {stone2}")
            if stone1 != stone2:
                heapq.heappush_max(stones, abs(stone1-stone2))
        return stones[0] if stones else 0