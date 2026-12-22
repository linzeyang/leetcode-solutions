"""
2104. Sum of Subarray Ranges

https://leetcode.com/problems/sum-of-subarray-ranges/

Weekly Contest 271
"""


class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        return self._sum_of_extreme(nums, is_max=True) - self._sum_of_extreme(
            nums, is_max=False
        )

    def _sum_of_extreme(self, nums: list[int], *, is_max: bool) -> int:
        stack: list[int] = []
        total: int = 0
        n: int = len(nums)

        for idx, num in enumerate(nums):
            while stack and (
                nums[stack[-1]] <= num if is_max else nums[stack[-1]] >= num
            ):
                top: int = stack.pop()
                left: int = stack[-1] if stack else -1
                total += nums[top] * (top - left) * (idx - top)

            stack.append(idx)

        while stack:
            top: int = stack.pop()
            left: int = stack[-1] if stack else -1
            total += nums[top] * (top - left) * (n - top)

        return total
