from typing import List

class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        if n == 0:
            return 0
        if n == 1:
            return cost[0]
        # prev2 = cost to reach i-2, prev1 = cost to reach i-1
        prev2, prev1 = cost[0], cost[1]
        for i in range(2, n):
            cur = cost[i] + min(prev1, prev2)
            prev2, prev1 = prev1, cur
        return min(prev1, prev2)