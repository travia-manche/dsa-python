"""
Given an array of stock values find the best day to buy and sell stock for maximum profit.
Example: [2, 9, 7, 1, 6, 2, 4]
Output: Day 1 Buy, Day 2 Sell. Profit: 7
"""


# Brute Force
# Time Complexity: O(n^2)
# Space Complexity: O(1)


def max_profit(nums):
    buy_date = 0
    sell_date = 0
    profit = 0

    for i in range(0, len(nums)):
        for j in range(i+1, len(nums)):
            if nums[j] - nums[i] > profit:
                profit = nums[j] - nums[i]
                buy_date = i
                sell_date = j

    if profit <= 0:
        return 0
    print("Buy Day: ", buy_date+1)
    print("Sell Day: ", sell_date+1)
    return profit


nums1 = [2, 9, 7, 1, 6, 2, 4]
print(max_profit(nums1))


# Optimal Approach
# Time Complexity: O(n)
# Space Complexity: O(1)


def max_profit(nums):
    min_value = float("inf")
    max_profit = 0
    for i in range(0, len(nums)):
        if nums[i] < min_value:
            min_value = nums[i]

        profit = nums[i] - min_value
        max_profit = max(max_profit, profit)

    return max_profit


print(max_profit([2, 9, 7, 1, 6, 2, 4]))