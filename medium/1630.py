"""1630. Arithmetic Subarrays"""


class Solution:
    def checkArithmeticSubarrays(
        self,
        nums: list[int],
        l: list[int],  # noqa: E741
        r: list[int],
    ) -> list[bool]:
        return [
            self._check(nums[low : high + 1]) for low, high in zip(l, r, strict=False)
        ]

    def _check(self, nums: list[int]) -> bool:
        if len(nums) < 3:
            return True

        nums.sort()

        diff: int = nums[0] - nums[1]

        for idx in range(1, len(nums) - 1):
            if nums[idx] - nums[idx + 1] != diff:
                return False

        return True
