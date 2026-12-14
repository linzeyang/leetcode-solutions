"""278. First Bad Version"""


# The isBadVersion API is already defined for you.
def isBadVersion(
    version: int,
) -> bool: ...  # ty: ignore[invalid-implicit-return-in-function-with-stub-body]


class Solution:
    def firstBadVersion(self, n: int) -> int:
        start, end = 1, n

        while start < end:
            pick: int = (start + end) // 2

            if isBadVersion(pick):
                end = pick
            else:
                start = pick + 1

        return end
