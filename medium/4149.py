"""
4149. Sum of Subarray Extremum Ratios III

https://leetcode.com/problems/sum-of-subarray-extremum-ratios-iii/

Weekly Contest 533
"""


class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        out: int = 0

        current: int = nums[0]
        section: int = 1

        for idx in range(1, len(nums)):
            if nums[idx] == current:
                section += 1
            else:
                out += (1 + section) * section // 2
                current = nums[idx]
                section = 1

        out += (1 + section) * section // 2

        return out
