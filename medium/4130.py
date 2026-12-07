"""
4130. Time Needed to Receive Candy

https://leetcode.com/problems/time-needed-to-receive-candy/

Biweekly Contest 197
"""


class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        time: int = 0

        while True:
            stock: int = 8

            if numAdults >= 4:
                numAdults -= 4
            else:
                stock += 4 - numAdults
                numAdults = 0

            if stock > numChildren:
                break

            numChildren -= stock
            time += 5

        return time
