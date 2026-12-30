class Solution:
    def isScramble(self, s1: str, s2: str) -> bool:
        from functools import lru_cache
        from collections import Counter

        if len(s1) != len(s2):
            return False

        @lru_cache(None)
        def solve(a, b):
            if a == b:
                return True

            if Counter(a) != Counter(b):
                return False

            n = len(a)

            for i in range(1, n):
                # Without swapping
                if (solve(a[:i], b[:i]) and
                    solve(a[i:], b[i:])):
                    return True

                # With swapping
                if (solve(a[:i], b[n-i:]) and
                    solve(a[i:], b[:n-i])):
                    return True

            return False

        return solve(s1, s2)