"""674. Longest Continuous Increasing Subsequence"""


class Solution:
    def findLengthOfLCIS(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 1

        max_count = 0
        count = pointer = 1

        while pointer < len(nums):
            if nums[pointer] > nums[pointer - 1]:
                count += 1
            else:
                max_count = max(max_count, count)

                count = 1

            pointer += 1

        max_count = max(max_count, count)

        return max_count
