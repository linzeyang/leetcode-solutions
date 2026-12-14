"""
4092. Binary Digit Score

https://leetcode.com/problems/binary-digit-score/

Weekly Contest 525
"""


class Solution:
    def calculateScore(self, a: int, b: int) -> int:
        s1: int = (a).bit_count()
        s2: int = (b).bit_count()

        if s1 >= s2:
            return s1 * s2

        return s2 // s1
