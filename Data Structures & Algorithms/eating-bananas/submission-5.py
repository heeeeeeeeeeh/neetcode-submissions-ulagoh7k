class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        minK = r
        maxK = r

        while l <= r:
            k = l + (r-l)//2

            time = 0
            for pile in piles:
                time += math.ceil(float(pile)/k)
            if time > h:
                l = k + 1
            else:
                minK = k
                r = k - 1
        return minK