"""
3713. Longest Balanced Substring I

https://leetcode.com/problems/longest-balanced-substring-i/

Weekly Contest 471
"""

from collections import Counter


class Solution:
    def longestBalanced(self, s: str) -> int:
        out: int = 0

        for idx in range(len(s)):
            counter: Counter[str] = Counter()

            for kdx in range(idx, len(s)):
                counter[s[kdx]] += 1

                if all(val == max(counter.values()) for val in counter.values()):
                    out = max(out, kdx - idx + 1)

        return out
