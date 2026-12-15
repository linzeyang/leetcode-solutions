"""
1404. Number of Steps to Reduce a Number in Binary Representation to One

https://leetcode.com/problems/number-of-steps-to-reduce-a-number-in-binary-representation-to-one/

Weekly Contest 183
"""


class Solution:
    def numSteps(self, s: str) -> int:
        out: int = 0
        num: int = int(s, base=2)

        while num > 1:
            if num & 1:
                num += 1
            else:
                num >>= 1

            out += 1

        return out


class Solution2:
    def numSteps(self, s: str) -> int:
        steps: int = 0
        carry: int = 0
        n: int = len(s)

        # Iterate from the last bit to the second bit (index n-1 down to 1)
        for i in range(n - 1, 0, -1):
            digit: int = int(s[i]) + carry
            if digit == 1:
                # Bit is 1 (odd): add 1 (make it even, carry=1) + divide by 2
                steps += 2
                carry = 1
            else:
                # Bit is 0 (even) or 2 (even with carry): divide by 2
                steps += 1
                # If digit is 0, carry remains 0. If digit is 2, carry remains 1.

        return steps + carry
