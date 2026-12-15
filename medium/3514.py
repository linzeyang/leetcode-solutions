"""
3514. Number of Unique XOR Triplets II

https://leetcode.com/problems/number-of-unique-xor-triplets-ii/

Biweekly Contest 154
"""

from typing import List


class Solution:
    def uniqueXorTriplets(self, nums: List[int]) -> int:
        # Remove duplicates as they don't contribute to new unique XOR values
        # (a ^ a ^ b = b, which is already in nums)
        unique_nums: list[int] = list(set(nums))

        # Max value is 1500, so XOR sums will be < 2048
        limit: int = 2048

        seen: list[bool] = [False] * limit

        for x in unique_nums:
            seen[x] = True

        pair_sums: list[bool] = [False] * limit
        active_pair_sums: list[int] = []

        for k, c in enumerate(unique_nums):
            # Try forming triplets with existing pairs
            for v in active_pair_sums:
                seen[v ^ c] = True

            # Update pairs for next iterations
            for i in range(k):
                p: int = unique_nums[i] ^ c

                if not pair_sums[p]:
                    pair_sums[p] = True
                    active_pair_sums.append(p)

        return sum(seen)
