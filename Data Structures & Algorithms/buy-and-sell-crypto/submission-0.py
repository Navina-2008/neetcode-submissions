class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price=prices[0]
        profit=0
        for i in range(0,len(prices)):
            if prices[i]<min_price:
                min_price=prices[i]
            else:
                p=prices[i]-min_price
                profit=max(profit,p)
        return profit