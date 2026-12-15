"""
3795. Minimum Subarray Length With Distinct Sum At Least K

https://leetcode.com/problems/minimum-subarray-length-with-distinct-sum-at-least-k/

Biweekly Contest 173
"""

from collections import Counter
from typing import List


class Solution:
    def minLength(self, nums: List[int], k: int) -> int:
        n: int = len(nums)
        min_len: int = n + 1  # Initialize with a value larger than any possible answer
        left: int = 0
        current_sum: int = 0
        freq: Counter[int] = Counter()

        for right in range(n):
            # Add current element to window
            if freq[nums[right]] == 0:
                current_sum += nums[right]

            freq[nums[right]] += 1

            # Try to shrink window while condition is satisfied
            while current_sum >= k and left <= right:
                min_len = min(min_len, right - left + 1)

                # Remove leftmost element
                freq[nums[left]] -= 1

                if freq[nums[left]] == 0:
                    current_sum -= nums[left]

                left += 1

        return min_len if min_len <= n else -1
