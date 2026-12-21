"""
4148. Total Character Score

https://leetcode.com/problems/total-character-score/

Weekly Contest 533
"""

from collections import Counter


class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        counter: Counter[str] = Counter(word)

        return sum(
            min(counter[char], limit) for char, limit in zip(chars, limits, strict=True)
        )
