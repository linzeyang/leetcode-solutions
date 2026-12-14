"""398. Random Pick Index"""

import secrets


class Solution:
    def __init__(self, nums: list[int]):
        self._con: dict[int, list[int]] = {}

        for idx, num in enumerate(nums):
            if num not in self._con:
                self._con[num] = [idx]
            else:
                self._con[num].append(idx)

    def pick(self, target: int) -> int:
        return secrets.choice(self._con[target])


# Your Solution object will be instantiated and called as such:
# obj = Solution(nums)
# param_1 = obj.pick(target)
