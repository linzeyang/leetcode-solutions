"""
1844. Replace All Digits with Characters

https://leetcode.com/problems/replace-all-digits-with-characters/

Biweekly Contest 51
"""


class Solution:
    def replaceDigits(self, s: str) -> str:
        out: list[str] = []

        for char in s:
            if char.isalpha():
                out.append(char)
            else:
                out.append(chr(ord(out[-1]) + int(char)))

        return "".join(out)
