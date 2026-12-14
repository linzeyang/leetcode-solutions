"""2859. Sum of Values at Indices With K Set Bits"""


class Solution:
    def sumIndicesWithKSetBits(self, nums: list[int], k: int) -> int:
        return sum(num for idx, num in enumerate(nums) if self._set_bits(idx) == k)

    @staticmethod
    def _set_bits(num: int) -> int:
        return (num).bit_count()
