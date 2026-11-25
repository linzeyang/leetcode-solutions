"""
4120. Count Dominant Elements

https://leetcode.com/problems/count-dominant-elements/

Weekly Contest 529
"""


class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 1

        out: int = 0

        for idx, num in enumerate(nums):
            if idx == 0:
                out += int(num >= nums[idx + 1])
            elif idx == len(nums) - 1:
                out += int(num >= nums[idx - 1])
            else:
                out += int(2 * num >= nums[idx - 1] + nums[idx + 1])

        return out
