"""
4145. Count Subarrays With Exactly Two Equal Endpoints

https://leetcode.com/problems/count-subarrays-with-exactly-two-equal-endpoints/

Biweekly Contest 198
"""


class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        out: int = 0
        seen: set[int] = set()

        for num in nums:
            if num in seen:
                out += 1
            else:
                seen.add(num)

        return out
