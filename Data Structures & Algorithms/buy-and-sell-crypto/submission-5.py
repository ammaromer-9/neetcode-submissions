class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lo = prices[0]
        hi = 0
        bp = 0

        for i in range(len(prices)):
            if lo > prices[i]:
                lo = prices[i]
            
            profit = prices[i] - lo
            bp = max(profit, bp)
        return bp

        