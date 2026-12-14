"""
4125. Find the Mirror Exception

https://leetcode.com/problems/find-the-mirror-exception/

Weekly Contest 530
"""


class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        out: int = -1
        nums_set: set[int] = set(nums)

        for num in nums_set:
            if int(str(num)[::-1]) not in nums_set:
                out = num
                break

        return out
