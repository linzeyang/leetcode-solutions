"""
3545. Minimum Deletions for At Most K Distinct Characters

https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/

Weekly Contest 449
"""

from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counter: Counter[str] = Counter(s)

        if len(counter) <= k:
            return 0

        return sum(sorted(counter.values())[: len(counter) - k])
