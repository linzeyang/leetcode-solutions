"""
3835. Count Subarrays With Cost Less Than or Equal to K

https://leetcode.com/problems/count-subarrays-with-cost-less-than-or-equal-to-k/

Weekly Contest 488
"""

from collections import deque
from typing import List


class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        n: int = len(nums)
        count: int = 0
        left: int = 0

        max_deque: deque[int] = deque()
        min_deque: deque[int] = deque()

        for right in range(n):
            while max_deque and nums[max_deque[-1]] <= nums[right]:
                max_deque.pop()
            max_deque.append(right)

            while min_deque and nums[min_deque[-1]] >= nums[right]:
                min_deque.pop()
            min_deque.append(right)

            while (
                left <= right
                and (nums[max_deque[0]] - nums[min_deque[0]]) * (right - left + 1) > k
            ):
                if max_deque[0] == left:
                    max_deque.popleft()
                if min_deque[0] == left:
                    min_deque.popleft()
                left += 1

            count += right - left + 1

        return count
