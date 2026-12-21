"""
4144. Sum of Subarray Extremum Ratios I

https://leetcode.com/problems/sum-of-subarray-extremum-ratios-i/

Biweekly Contest 198
"""


class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        out: float = 0

        for idx, num in enumerate(nums):
            mx: int = num
            mn: int = num
            out += 1

            for jdx in range(idx + 1, len(nums)):
                mx = max(mx, nums[jdx])
                mn = min(mn, nums[jdx])
                out += mx / mn

        return round(out, 5)
