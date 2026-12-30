"""
2053. Kth Distinct String in an Array

https://leetcode.com/problems/kth-distinct-string-in-an-array/

Biweekly Contest 64
"""

from collections import Counter
from typing import List


class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        counter: Counter[str] = Counter(arr)

        distinct_strings: tuple[str, ...] = tuple(
            string for string, count in counter.items() if count == 1
        )

        return distinct_strings[k - 1] if len(distinct_strings) >= k else ""
