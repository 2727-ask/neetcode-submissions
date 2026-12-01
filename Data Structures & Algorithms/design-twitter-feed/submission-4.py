# Python
import heapq
from collections import defaultdict, deque

class Twitter:
    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(deque)       # userId -> deque of (time, tweetId) with newest at left
        self.following = defaultdict(set)      # userId -> set of followeeIds

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        dq = self.tweets[userId]
        dq.appendleft((self.time, tweetId))
        if len(dq) > 10:                       # keep only recent 10 per user for efficiency
            dq.pop()

    def getNewsFeed(self, userId: int) -> list[int]:
        heap = []
        seen_followees = self.following[userId].copy()
        seen_followees.add(userId)
        for fid in seen_followees:
            dq = self.tweets.get(fid)
            if dq:
                t, tid = dq[0]
                # store (neg_time, tweetId, userId, index_in_deque)
                heapq.heappush(heap, (-t, tid, fid, 0))
        res = []
        while heap and len(res) < 10:
            negt, tid, fid, idx = heapq.heappop(heap)
            res.append(tid)
            dq = self.tweets[fid]
            nxt = idx + 1
            if nxt < len(dq):
                nt, ntid = dq[nxt]
                heapq.heappush(heap, (-nt, ntid, fid, nxt))
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.following.get(followerId, set()):
            self.following[followerId].remove(followeeId)