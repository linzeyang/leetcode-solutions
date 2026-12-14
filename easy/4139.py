"""
4139. Longest Subsequence With Prime Differences I

https://leetcode.com/problems/longest-subsequence-with-prime-differences-i/

Weekly Contest 532
"""

from math import ceil


class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        return ceil(len(nums) / 2)
