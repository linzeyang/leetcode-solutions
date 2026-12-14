"""1800. Maximum Ascending Subarray Sum"""


class Solution:
    def maxAscendingSum(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        out = nums[0]
        summ = nums[0]

        for idx in range(1, len(nums)):
            if nums[idx] > nums[idx - 1]:
                summ += nums[idx]
            else:
                out = max(out, summ)
                summ = nums[idx]

        out = max(out, summ)

        return out
