"""
1614. Maximum Nesting Depth of the Parentheses

https://leetcode.com/problems/maximum-nesting-depth-of-the-parentheses/

Weekly Contest 210
"""


class Solution:
    def maxDepth(self, s: str) -> int:
        stack: list[str] = []
        out: int = 0

        for char in s:
            if char == "(":
                stack.append(char)
                out = max(out, len(stack))
            elif char == ")":
                stack.pop()

        return out
