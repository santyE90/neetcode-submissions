class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1

        currmax = 0
        while r < len(prices):
            profit = prices[r] - prices[l]
            if prices[l] < prices[r]:
                r += 1
                currmax = max(profit, currmax)
            elif prices[l] > prices[r]:
                l += 1
                currmax = max(profit, currmax)
            else:
                r += 1
                currmax = max(profit, currmax)

        return currmax