"""1356. Sort Integers by The Number of 1 Bits"""


class Solution:
    """
    https://leetcode.com/problems/sort-integers-by-the-number-of-1-bits/
    Biweekly Contest 20
    """

    def sortByBits(self, arr: list[int]) -> list[int]:
        return sorted(arr, key=lambda num: ((num).bit_count(), num))
