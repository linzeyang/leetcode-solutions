"""
1552. Magnetic Force Between Two Balls

https://leetcode.com/problems/magnetic-force-between-two-balls/

Weekly Contest 202
"""

from typing import List


class Solution:
    def maxDistance(self, position: List[int], m: int) -> int:
        # Sort the basket positions
        position.sort()

        # Binary search range: the force is at most the total span split into m - 1 gaps
        left: int = 1
        right: int = (position[-1] - position[0]) // (m - 1)

        # Binary search
        result: int = 0

        while left <= right:
            mid: int = (left + right) // 2  # The minimum force being tried

            # Check whether m balls can be placed so any two are at least mid apart
            if can_place_balls(position, m, mid):
                result = mid  # Update the result
                left = mid + 1  # Try a larger value
            else:
                right = mid - 1  # Try a smaller value

        return result


def can_place_balls(position: list[int], m: int, min_force: int) -> bool:
    count = 1  # One ball has been placed in the first basket
    last_position = position[0]

    # Traverse the basket positions and try to place balls
    for pos in position[1:]:
        if pos - last_position >= min_force:
            count += 1
            last_position = pos
            if count >= m:
                return True  # Successfully placed m balls

    return False  # Unable to place m balls
