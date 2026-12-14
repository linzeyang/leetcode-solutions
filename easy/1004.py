"""1004. Max Consecutive Ones III"""


class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = right = num_of_zero = max_count = 0

        while right < len(nums):
            if not nums[right]:
                if num_of_zero == k:
                    count = right - left

                    max_count = max(max_count, count)

                    while num_of_zero == k:
                        if not nums[left]:
                            num_of_zero -= 1
                        left += 1
                else:
                    num_of_zero += 1
                    right += 1
            else:
                right += 1

        if not max_count and num_of_zero:
            return len(nums)

        max_count = max(max_count, right - left)

        return max_count
