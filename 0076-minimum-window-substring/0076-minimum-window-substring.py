class Solution:
    def minWindow(self, s: str, t: str) -> str:
        from collections import Counter

        if not s or not t:
            return ""

        need = Counter(t)
        window = {}

        left = 0
        have = 0
        required = len(need)

        result = [-1, 0, 0]

        for right, char in enumerate(s):
            window[char] = window.get(char, 0) + 1

            if char in need and window[char] == need[char]:
                have += 1

            while have == required:
                if result[0] == -1 or right - left + 1 < result[0]:
                    result = [right - left + 1, left, right]

                left_char = s[left]
                window[left_char] -= 1

                if left_char in need and window[left_char] < need[left_char]:
                    have -= 1

                left += 1

        if result[0] == -1:
            return ""

        return s[result[1]:result[2] + 1]