# Python
import heapq

class MedianFinder:

    def __init__(self):
        # max-heap (store negatives) for lower half
        self.low = []
        # min-heap for upper half
        self.high = []

    def addNum(self, num: int) -> None:
        # push into low (as max-heap)
        if not self.low or num <= -self.low[0]:
            heapq.heappush(self.low, -num)
        else:
            heapq.heappush(self.high, num)
        # rebalance so len(low) == len(high) or len(low) == len(high) + 1
        if len(self.low) < len(self.high):
            heapq.heappush(self.low, -heapq.heappop(self.high))
        elif len(self.low) > len(self.high) + 1:
            heapq.heappush(self.high, -heapq.heappop(self.low))

    def findMedian(self) -> float:
        if len(self.low) > len(self.high):
            return float(-self.low[0])
        return ( -self.low[0] + self.high[0] ) / 2.0