class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        min_price = float('inf')
        for price in prices:
            if min_price > price:
                min_price = price
            if profit < price - min_price:
                profit = price - min_price
        return profit            
        