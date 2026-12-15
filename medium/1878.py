"""
1878. Get Biggest Three Rhombus Sums in a Grid

https://leetcode.com/problems/get-biggest-three-rhombus-sums-in-a-grid/

Biweekly Contest 53
"""

import heapq


class Solution:
    def getBiggestThree(self, grid: list[list[int]]) -> list[int]:
        """Return the three largest distinct rhombus perimeter sums."""
        rows: int = len(grid)
        cols: int = len(grid[0])

        diag_dr: list[list[int]] = [[0] * (cols + 1) for _ in range(rows + 1)]
        diag_dl: list[list[int]] = [[0] * (cols + 1) for _ in range(rows + 1)]

        for row in range(rows):
            for col in range(cols):
                diag_dr[row + 1][col + 1] = diag_dr[row][col] + grid[row][col]
                diag_dl[row + 1][col] = diag_dl[row][col + 1] + grid[row][col]

        top3: list[int] = []
        in_heap: set[int] = set()

        def add_candidate(value: int) -> None:
            if value in in_heap:
                return

            if len(top3) < 3:
                heapq.heappush(top3, value)
                in_heap.add(value)
                return

            if value > top3[0]:
                removed: int = heapq.heapreplace(top3, value)
                in_heap.remove(removed)
                in_heap.add(value)

        for top_row in range(rows):
            for top_col in range(cols):
                add_candidate(grid[top_row][top_col])

                max_k: int = min(
                    top_col,
                    cols - 1 - top_col,
                    (rows - 1 - top_row) // 2,
                )

                for k in range(1, max_k + 1):
                    right_row: int = top_row + k
                    right_col: int = top_col + k
                    bottom_row: int = top_row + 2 * k
                    left_row: int = top_row + k
                    left_col: int = top_col - k

                    edge_1: int = (
                        diag_dr[right_row + 1][right_col + 1]
                        - diag_dr[top_row][top_col]
                    )
                    edge_2: int = (
                        diag_dl[bottom_row + 1][top_col]
                        - diag_dl[right_row][right_col + 1]
                    )
                    edge_3: int = (
                        diag_dr[bottom_row + 1][top_col + 1]
                        - diag_dr[left_row][left_col]
                    )
                    edge_4: int = (
                        diag_dl[left_row + 1][left_col] - diag_dl[top_row][top_col + 1]
                    )

                    perimeter: int = edge_1 + edge_2 + edge_3 + edge_4
                    perimeter -= (
                        grid[top_row][top_col]
                        + grid[right_row][right_col]
                        + grid[bottom_row][top_col]
                        + grid[left_row][left_col]
                    )
                    add_candidate(perimeter)

        return sorted(top3, reverse=True)
