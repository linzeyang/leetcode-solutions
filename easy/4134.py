"""
4134. K-Step Array Simulation

https://leetcode.com/problems/k-step-array-simulation/

Weekly Contest 531
"""


class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        for _ in range(k):
            updated: list[int] = nums[:]

            for idx, num in enumerate(nums):
                if idx > 0 and num > nums[idx - 1]:
                    updated[idx] += 1
                if idx < len(nums) - 1 and num <= nums[idx + 1]:
                    updated[idx] -= 1

            nums = updated

        return nums
