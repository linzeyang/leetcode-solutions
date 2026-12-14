"""
4140. Count Pairs With Equal Digit Sum and Index Gap

https://leetcode.com/problems/count-pairs-with-equal-digit-sum-and-index-gap/

Weekly Contest 532
"""


class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:

        def digit_sum(num: int) -> int:
            return sum(int(digit) for digit in str(num))

        sums: list[int] = [digit_sum(num) for num in nums]
        counts: list[int] = [0] * (max(sums) + 1)

        out: int = 0

        for idx, value in enumerate(sums):
            if idx >= d:
                counts[sums[idx - d]] += 1

            out += counts[value]

        return out
