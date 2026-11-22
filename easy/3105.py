"""
3105. Longest Strictly Increasing or Strictly Decreasing Subarray

https://leetcode.com/problems/longest-strictly-increasing-or-strictly-decreasing-subarray/

Weekly Contest 392
"""

from typing import List


class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        max_inc: int = 1
        current_inc: int = 1
        max_dec: int = 1
        current_dec: int = 1

        for idx in range(1, len(nums)):
            if nums[idx] > nums[idx - 1]:
                current_inc += 1

                max_dec = max(max_dec, current_dec)
                current_dec = 1
            elif nums[idx] < nums[idx - 1]:
                current_dec += 1

                max_inc = max(max_inc, current_inc)
                current_inc = 1
            else:
                max_inc = max(max_inc, current_inc)
                current_inc = 1

                max_dec = max(max_dec, current_dec)
                current_dec = 1

        max_inc = max(max_inc, current_inc)
        max_dec = max(max_dec, current_dec)

        return max(max_inc, max_dec)
