class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy, sell = 0, 1
        maxP = 0
        for sell in range(len(prices)):
            if prices[buy] > prices[sell]:
                buy = sell
            else:
                maxP = max(maxP, prices[sell]-prices[buy])
        return maxP