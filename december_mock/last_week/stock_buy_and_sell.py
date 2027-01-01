# 10.11

class Solution:
    def max_profit(self, prices: list[int]) -> int:
        """Find the maximum profit by buying and selling a stock.
        Prices is non-empty positive integer array.

        Args:
            prices: integer array representing price of stock on consecutive days
        Returns:
            int: total profit by buying and selling a stock
        Time complexity: O(n) - n = len(prices)
        Space complexity: O(1)
        """

        # prices = [10, 30, 80, 20]

        profit = 0
        buy_day, sell_day = 0, 1
        while sell_day < len(prices):
            if prices[buy_day] < prices[sell_day]:
                profit = max(profit, prices[sell_day] - prices[buy_day])
                sell_day += 1
            else:
                buy_day = sell_day
                sell_day += 1
        return profit

s = Solution()

assert s.max_profit([0,0,0]) == 0
assert s.max_profit([10,100]) == 90
assert s.max_profit([100, 10]) == 0
assert s.max_profit([10,30,90,10,50]) == 80
assert s.max_profit([9,8,7,6]) == 0
assert s.max_profit([10,20,30,40,50]) == 40
print("all tests passed")