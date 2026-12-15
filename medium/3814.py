"""
3814. Maximum Capacity Within Budget

https://leetcode.com/problems/maximum-capacity-within-budget/

Weekly Contest 485
"""

from bisect import bisect_left


class Solution:
    def maxCapacity(self, costs: list[int], capacity: list[int], budget: int) -> int:
        machines: list[tuple[int, int]] = sorted(zip(costs, capacity, strict=True))
        n: int = len(machines)
        pref_max: list[int] = [0] * n

        max1: int = 0

        for idx, (cost, cap) in enumerate(machines):
            max1 = max(max1, cap) if cost < budget else max1
            pref_max[idx] = max(pref_max[idx - 1], cap) if idx > 0 else cap

        max2: int = 0
        costs_sorted: list[int] = [cost for cost, _ in machines]

        for idx, (cost, cap) in enumerate(machines):
            remaining: int = budget - cost

            if remaining <= 0:
                continue

            jdx: int = bisect_left(costs_sorted, remaining, 0, idx) - 1

            if jdx >= 0:
                max2 = max(max2, cap + pref_max[jdx])

        return max(max1, max2)
