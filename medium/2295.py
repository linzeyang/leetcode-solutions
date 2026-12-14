"""
2295. Replace Elements in an Array

https://leetcode.com/problems/replace-elements-in-an-array/

Weekly Contest 296
"""


class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mapping: dict[int, int] = {num: idx for idx, num in enumerate(nums)}

        for a, b in operations:
            idx: int = mapping.pop(a)
            mapping[b] = idx
            nums[idx] = b

        return nums
