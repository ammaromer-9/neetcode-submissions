class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lo = prices[0]
        hi = 0
        bp = 0

        for price in prices:
            if lo > price:
                lo = price
            
            profit = price - lo
            bp = max(profit, bp)
        return bp

        