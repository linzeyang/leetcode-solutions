"""
3722. Lexicographically Smallest String After Reverse

https://leetcode.com/problems/lexicographically-smallest-string-after-reverse/

Biweekly Contest 168
"""


class Solution:
    def lexSmallest(self, s: str) -> str:
        length: int = len(s)
        best: str | None = None

        for k in range(1, length + 1):
            # Reverse prefix of length k
            cand_prefix: str = s[:k][::-1] + s[k:]

            if best is None or cand_prefix < best:
                best = cand_prefix

            # Reverse suffix of length k
            cand_suffix: str = s[: length - k] + s[length - k :][::-1]

            best = min(best, cand_suffix)

        # Exactly one operation is required; k=1 leaves the string unchanged, so
        # returning original s is allowed when it is already minimal.
        return best or s
