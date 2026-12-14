"""53. Maximum Subarray"""


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        out = current = nums[0]

        for idx in range(1, len(nums)):
            if current <= 0:
                current = nums[idx]
            else:
                current += nums[idx]

            out = max(out, current)

        return out
