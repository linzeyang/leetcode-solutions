"""
3519. Count Numbers with Non-Decreasing Digits

https://leetcode.com/problems/count-numbers-with-non-decreasing-digits/

Weekly Contest 445
"""

from functools import cache

# digit DP over the base-b representation, counting the valid numbers up to r and
# up to l - 1 instead of iterating the whole range.


MOD: int = 1_000_000_007


class Solution:
    def countNumbers(self, l: str, r: str, b: int) -> int:  # noqa: E741
        low: int = int(l)
        high: int = int(r)

        return (
            count_up_to(value=high, base=b) - count_up_to(value=low - 1, base=b)
        ) % MOD


def count_up_to(value: int, base: int) -> int:
    """Count integers in [0, value] whose base-``base`` digits never decrease."""

    if value < 0:
        return 0

    digits: list[int] = []

    while value:
        value, digit = divmod(value, base)
        digits.append(digit)

    digits.reverse()

    length: int = len(digits)

    @cache
    def dp(position: int, tight: bool, last: int) -> int:
        if position == length:
            return 1

        bound: int = digits[position] if tight else base - 1
        total: int = 0

        for digit in range(bound + 1):
            if digit < last:
                continue

            # ``last == -1`` means the number has no significant digit yet
            next_last: int = last if digit == 0 and last < 0 else digit
            total += dp(position + 1, tight and digit == bound, next_last)

        return total % MOD

    return dp(0, True, -1)
