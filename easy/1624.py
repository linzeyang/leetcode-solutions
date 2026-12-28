"""1624. Largest Substring Between Two Equal Characters"""


class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        temp: dict[str, tuple[int, int | None]] = {}

        for idx, char in enumerate(s):
            if char not in temp:
                temp[char] = (idx, None)
            else:
                temp[char] = (temp[char][0], idx)

        out = max(temp.values(), key=lambda lis: (lis[1] or -1) - lis[0])

        end = out[1]

        if end is None:
            return -1

        return end - out[0] - 1
