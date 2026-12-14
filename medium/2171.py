"""2171. Removing Minimum Number of Magic Beans"""


class Solution:
    def minimumRemoval(self, beans: list[int]) -> int:
        beans.sort()
        summ = beans_to_keep = 0

        for idx, num in enumerate(beans):
            summ += num
            sub = (len(beans) - idx) * num

            beans_to_keep = max(beans_to_keep, sub)

        return summ - beans_to_keep
