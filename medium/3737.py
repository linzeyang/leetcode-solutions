"""3737. Count Subarrays With Majority Element I"""

from typing import List


class Fenwick:
    def __init__(self, n: int) -> None:
        self.n: int = n
        self.bit: list[int] = [0] * (n + 1)

    def update(self, idx: int, delta: int) -> None:
        while idx <= self.n:
            self.bit[idx] += delta
            idx += idx & -idx

    def query(self, idx: int) -> int:
        s: int = 0

        while idx > 0:
            s += self.bit[idx]
            idx -= idx & -idx

        return s


class Solution:
    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:
        """
        Count subarrays where `target` is the majority element
        (appears strictly more than half).

        Observation:
        Map each element to +1 if it equals `target`, else -1. For any subarray,
        the sum of this transformed array equals
        (#target) - (#non-target) = 2*count(target) - length.
        The majority condition (count(target) > length/2) is equivalent to sum > 0.

        Thus, we count subarrays with positive sum.

        Efficient counting (O(n log n)):
        Using prefix sums P[0..n] of the transformed array,
        a subarray [i..j] has positive sum iff P[j+1] > P[i].
        The answer equals the number of pairs (i < j) with P[j] > P[i].
        We count these pairs via coordinate compression and a Fenwick Tree
        (Binary Indexed Tree).

        # Note: A simpler O(n^2) nested-loop method also works for small n,
        # but this version scales better.
        """
        n: int = len(nums)

        # Build transformed array: +1 for target, -1 otherwise
        # and compute prefix sums P[0..n]
        pref: list[int] = [0] * (n + 1)

        for i in range(n):
            pref[i + 1] = pref[i] + (1 if nums[i] == target else -1)

        # Coordinate compression of prefix sums (for Fenwick tree indexing)
        vals: list[int] = sorted(set(pref))
        rank: dict[int, int] = {v: i + 1 for i, v in enumerate(vals)}  # 1-indexed ranks

        bit: Fenwick = Fenwick(n=len(vals))
        ans: int = 0

        # Iterate over prefix indices; for each pref[j],
        # count previous pref[i] < pref[j]
        for j in range(n + 1):
            rj: int = rank[pref[j]]
            ans += bit.query(idx=rj - 1)  # strictly less than current
            bit.update(idx=rj, delta=1)

        return ans
