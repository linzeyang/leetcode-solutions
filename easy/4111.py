"""
4111. Count Consistent Subarrays I

https://leetcode.com/problems/count-consistent-subarrays-i/

Weekly Contest 528
"""


class Solution:
    def countConsistent(self, nums: list[int]) -> int:
        out: int = 0

        for idx, num in enumerate(nums):
            out += 1

            minn: int = num
            andd: int = num

            for numm in nums[idx + 1 :]:
                minn = min(minn, numm)
                andd = andd & numm

                if minn == andd:
                    out += 1

        return out
