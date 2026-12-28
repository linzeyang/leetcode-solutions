"""
4153. Maximum Reachable Level

https://leetcode.com/problems/maximum-reachable-level/

Weekly Contest 534
"""


class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        if x >= 70:
            return min(100, x + t // slowRate)

        if t // fastRate >= 70 - x:
            return min(100, 70 + (t - (70 - x) * fastRate) // slowRate)

        return x + t // fastRate
