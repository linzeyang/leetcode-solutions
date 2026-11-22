"""
2124. Check if All A's Appears Before All B's

https://leetcode.com/problems/check-if-all-as-appears-before-all-bs/

Weekly Contest 274
"""


class Solution:
    def checkString(self, s: str) -> bool:
        idx_a: int = -1
        idx_b: int = -1

        for idx, char in enumerate(s):
            if char == "a":
                idx_a = idx
            elif char == "b" and idx_b == -1:
                idx_b = idx

        return idx_b == -1 or idx_a < idx_b
