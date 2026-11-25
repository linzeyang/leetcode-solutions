"""
4117. Minimum Range After Sum Operations

https://leetcode.com/problems/minimum-range-after-sum-operations/

Biweekly Contest 196
"""


class Solution:
    def minRange(self, a: int, b: int, c: int) -> int:
        a, b, c = sorted([a, b, c])

        while c - a > b:
            c = a + b

        return c - a
