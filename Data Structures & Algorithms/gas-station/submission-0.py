class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        total = surplus = 0
        start = 0
        for i in range(len(gas)):
            d = gas[i] - cost[i]
            total += d
            surplus += d
            if surplus < 0:
                start = i + 1
                surplus = 0
        return start if total >= 0 else -1