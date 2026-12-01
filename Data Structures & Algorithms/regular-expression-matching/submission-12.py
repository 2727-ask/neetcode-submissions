class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        from functools import lru_cache

        @lru_cache(None)
        def dp(i, j):
            # i: index in s, j: index in p
            if j == len(p):
                return i == len(s)
            first = i < len(s) and (p[j] == s[i] or p[j] == '.')
            if j + 1 < len(p) and p[j+1] == '*':
                # zero occurrences OR one occurrence and stay on same pattern j
                return dp(i, j+2) or (first and dp(i+1, j))
            else:
                return first and dp(i+1, j+1)

        return dp(0, 0)