"""
4116. Assign Umbrella on Rainy Days

https://leetcode.com/problems/assign-umbrella-on-rainy-days/

Biweekly Contest 196
"""


class Solution:
    def assignUmbrella(self, rain: list[int]) -> list[str]:
        alice: int = 0
        bob: int = 0

        out: list[str] = []

        for idx, rainy in enumerate(rain):
            if rainy:
                if idx == len(rain) - 1 or not rain[idx + 1] or alice > bob:
                    bob += 1
                    out.append("Bob")
                else:
                    alice += 1
                    out.append("Alice")
            else:
                out.append("None")

        return out
