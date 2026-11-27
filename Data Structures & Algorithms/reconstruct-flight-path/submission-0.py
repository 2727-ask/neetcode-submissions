import heapq
from collections import defaultdict

class Solution:
    def findItinerary(self, tickets):
        graph = defaultdict(list)
        for a,b in tickets:
            heapq.heappush(graph[a], b)
        path = []
        def visit(node):
            heap = graph[node]
            while heap:
                nxt = heapq.heappop(heap)
                visit(nxt)
            path.append(node)
        visit("JFK")
        return path[::-1]