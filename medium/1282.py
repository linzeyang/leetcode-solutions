"""1282. Group the People Given the Group Size They Belong To"""


class Solution:
    def groupThePeople(self, groupSizes: list[int]) -> list[list[int]]:
        temp: dict[int, list[int]] = {}
        out = []

        for idx, num in enumerate(groupSizes):
            if num not in temp:
                temp[num] = [idx]
            elif len(temp[num]) < num:
                temp[num].append(idx)
            else:
                out.append(temp[num])
                temp[num] = [idx]

        for lis in temp.values():
            out.append(lis.copy())

        return out
