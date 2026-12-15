"""
3719. Longest Balanced Subarray I

https://leetcode.com/problems/longest-balanced-subarray-i/

Weekly Contest 472
"""


class Solution:
    def longestBalanced(self, nums: list[int]) -> int:
        """Return the maximum length of a balanced subarray."""
        out: int = 0
        distinct: list[int] = sorted(set(nums))
        value_to_idx: dict[int, int] = {
            value: idx for idx, value in enumerate(distinct)
        }
        size: int = len(distinct)
        last_seen_even: list[int] = [-1] * size
        last_seen_odd: list[int] = [-1] * size

        for left in range(len(nums)):
            distinct_even: int = 0
            distinct_odd: int = 0
            current: int = 0

            for right in range(left, len(nums)):
                num: int = nums[right]
                idx: int = value_to_idx[num]

                if num & 1:
                    if last_seen_odd[idx] != left:
                        last_seen_odd[idx] = left
                        distinct_odd += 1
                else:
                    if last_seen_even[idx] != left:
                        last_seen_even[idx] = left
                        distinct_even += 1

                if distinct_even == distinct_odd:
                    current = right - left + 1

            out = max(out, current)

        return out
