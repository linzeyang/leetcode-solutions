"""
1961. Check If String Is a Prefix of Array

https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/

Weekly Contest 253
"""

from typing import List


class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        len_s: int = len(s)
        aggre: int = 0

        for idx, word in enumerate(words):
            aggre += len(word)

            if aggre == len_s:
                break

            if aggre > len_s:
                return False
        else:
            return False

        return s == "".join(words[: idx + 1])
