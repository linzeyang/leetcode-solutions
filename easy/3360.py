"""
3360. Stone Removal Game

https://leetcode.com/problems/stone-removal-game/

Biweekly Contest 144
"""


class Solution:
    def canAliceWin(self, n: int) -> bool:
        if n < 10:
            return False

        target: int = 10
        is_alice: bool = True

        while n >= target:
            n -= target
            target -= 1
            is_alice = not is_alice

        return not is_alice
