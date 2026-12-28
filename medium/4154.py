"""
4154. Permutation Difference Between Two Strings II

https://leetcode.com/problems/permutation-difference-between-two-strings-ii/

Weekly Contest 534
"""

from collections import deque


class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        storage: dict[str, list[deque[int]]] = {}

        out: int = 0

        for idx, char in enumerate(s):
            t_char: str = t[idx]

            if char not in storage:
                storage[char] = [deque([idx]), deque()]
            else:
                q1, q2 = storage[char]

                q1.append(idx)

                if q1 and q2:
                    out += abs(q1.popleft() - q2.popleft())

            if t_char not in storage:
                storage[t_char] = [deque(), deque([idx])]
            else:
                q1, q2 = storage[t_char]

                q2.append(idx)

                if q1 and q2:
                    out += abs(q1.popleft() - q2.popleft())

        return out
