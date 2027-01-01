class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lo = prices[0]
        hi = 0
        bp = 0

        for i in prices:
            if lo > i:
                lo = i
            
            profit = i - lo
            bp = max(profit, bp)
        return bp

        