"""485. Max Consecutive Ones"""


class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        maxx = current = 0

        for num in nums:
            if num:
                current += 1
            elif not num and current:
                maxx = max(maxx, current)
                current = 0

        maxx = max(maxx, current)

        return maxx
