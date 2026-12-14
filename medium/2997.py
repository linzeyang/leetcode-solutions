"""2997. Minimum Number of Operations to Make Array XOR Equal to K"""


class Solution:
    def minOperations(self, nums: list[int], k: int) -> int:
        xor = nums[0]

        for num in nums[1:]:
            xor ^= num

        return (xor ^ k).bit_count()
