class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        minP = [prices[0]]*len(prices)
        maxP = [prices[-1]]*len(prices)

        for i in range(1,len(prices)):
            minP[i] = min(prices[i], minP[i-1])
        
        for i in range(len(prices)-2,-1, -1):
            maxP[i] = max(prices[i], maxP[i+1])

        return max([b-a for a,b in zip(minP, maxP)])

