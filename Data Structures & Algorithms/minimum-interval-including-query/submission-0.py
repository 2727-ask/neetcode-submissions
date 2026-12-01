# Python
from typing import List
import heapq

class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        n = len(queries)
        qidx = sorted([(q, i) for i, q in enumerate(queries)])
        intervals.sort()  # sort by left asc (then right)
        res = [-1] * n
        heap = []  # (length, right)
        j = 0
        for q, i in qidx:
            # push intervals whose left <= q
            while j < len(intervals) and intervals[j][0] <= q:
                l, r = intervals[j]
                length = r - l + 1
                heapq.heappush(heap, (length, r))
                j += 1
            # pop intervals that end before q
            while heap and heap[0][1] < q:
                heapq.heappop(heap)
            if heap:
                res[i] = heap[0][0]
            else:
                res[i] = -1
        return res