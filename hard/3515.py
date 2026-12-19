"""
3515. Shortest Path in a Weighted Tree

https://leetcode.com/problems/shortest-path-in-a-weighted-tree/

Biweekly Contest 154
"""

# flatten the tree with an Euler tour, then keep the edge weight changes as
# range additions on the subtree interval, so both query types run in
# O(log n) (Fenwick tree with range add / point query).


class FenwickTree:
    """Fenwick tree supporting range additions and point queries."""

    def __init__(self, size: int) -> None:
        self.size: int = size
        self.tree: list[int] = [0] * (size + 1)

    def add(self, index: int, delta: int) -> None:
        """Add ``delta`` at 0-based ``index`` of the difference array."""

        index += 1

        while index <= self.size:
            self.tree[index] += delta
            index += index & -index

    def range_add(self, left: int, right: int, delta: int) -> None:
        """Add ``delta`` to every element in the inclusive 0-based range."""

        self.add(index=left, delta=delta)

        if right + 1 < self.size:
            self.add(index=right + 1, delta=-delta)

    def point_query(self, index: int) -> int:
        """Return the accumulated delta at 0-based ``index``."""

        total: int = 0
        index += 1

        while index > 0:
            total += self.tree[index]
            index -= index & -index

        return total


class Solution:
    def treeQueries(
        self, n: int, edges: list[list[int]], queries: list[list[int]]
    ) -> list[int]:
        graph: list[list[tuple[int, int]]] = [[] for _ in range(n + 1)]

        for u, v, weight in edges:
            graph[u].append((v, weight))
            graph[v].append((u, weight))

        parent: list[int] = [0] * (n + 1)
        edge_weight: list[int] = [0] * (n + 1)
        distance: list[int] = [0] * (n + 1)
        order: list[int] = []
        visited: list[bool] = [False] * (n + 1)
        visited[1] = True
        stack: list[int] = [1]

        while stack:
            node: int = stack.pop()
            order.append(node)

            for neighbor, weight in graph[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    parent[neighbor] = node
                    edge_weight[neighbor] = weight
                    distance[neighbor] = distance[node] + weight
                    stack.append(neighbor)

        # Every subtree occupies a contiguous slice of the DFS preorder
        tin: list[int] = [0] * (n + 1)

        for index, node in enumerate(order):
            tin[node] = index

        subtree_size: list[int] = [1] * (n + 1)
        for node in reversed(order):
            if parent[node]:
                subtree_size[parent[node]] += subtree_size[node]

        tree = FenwickTree(size=n)
        out: list[int] = []

        for query in queries:
            if query[0] == 1:
                _, u, v, new_weight = query
                child: int = u if parent[u] == v else v
                delta: int = new_weight - edge_weight[child]

                if delta:
                    edge_weight[child] = new_weight
                    tree.range_add(
                        left=tin[child],
                        right=tin[child] + subtree_size[child] - 1,
                        delta=delta,
                    )
            else:
                out.append(distance[query[1]] + tree.point_query(index=tin[query[1]]))

        return out
