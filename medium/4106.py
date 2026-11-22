"""
4106. Find Mismatched Segments Between Two Strings

https://leetcode.com/problems/find-mismatched-segments-between-two-strings/

Weekly Contest 527
"""


class Solution:
    def findMismatchedSegments(self, s1: str, s2: str) -> list[list[str]]:
        out: list[list[str]] = []

        temp1: list[str] = []
        temp2: list[str] = []

        for idx, char in enumerate(s1):
            if char != s2[idx]:
                temp1.append(char)
                temp2.append(s2[idx])
            elif temp1:
                out.append(["".join(temp1), "".join(temp2)])
                temp1.clear()
                temp2.clear()

        if temp1:
            out.append(["".join(temp1), "".join(temp2)])

        return out
