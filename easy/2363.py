"""2363. Merge Similar Items"""


class Solution:
    def mergeSimilarItems(
        self, items1: list[list[int]], items2: list[list[int]]
    ) -> list[list[int]]:
        dic: dict[int, int] = {item[0]: item[1] for item in items1}

        for v, w in items2:
            if v not in dic:
                dic[v] = w
            else:
                dic[v] += w

        def _key(t: list[int]) -> int:
            return t[0]

        return sorted([[k, v] for k, v in dic.items()], key=_key)
