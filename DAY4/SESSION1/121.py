class Solution(object):
    def maxProfit(self, prices):
        min_price=prices[0]
        maxprofit=0
        for i in range(1,len(prices)):
            currprice=prices[i]
            profit=currprice-min_price 
            maxprofit=max(maxprofit,profit)
            min_price=min(min_price,currprice)
        return maxprofit
s=Solution()
print(s.maxProfit([7,1,5,3,6,4]))