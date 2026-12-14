"""
2086. Minimum Number of Food Buckets to Feed the Hamsters

https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/

Biweekly Contest 66
"""


class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if len(hamsters) == 1:
            return -1 if hamsters == "H" else 0

        ham_list: list[str] = list(hamsters)

        out: int = 0

        for idx in range(len(ham_list)):
            if ham_list[idx] in (".", "F"):
                continue

            if idx == 0:
                if ham_list[idx + 1] == "H":
                    return -1
                ham_list[idx + 1] = "F"
                out += 1
            elif idx == len(ham_list) - 1:
                if ham_list[idx - 1] == "H":
                    return -1
                if ham_list[idx - 1] == ".":
                    ham_list[idx - 1] = "F"
                    out += 1
            elif ham_list[idx - 1] == "H" and ham_list[idx + 1] == "H":
                return -1
            elif ham_list[idx - 1] != "F":
                if ham_list[idx + 1] == ".":
                    ham_list[idx + 1] = "F"
                    out += 1
                elif ham_list[idx - 1] == ".":
                    ham_list[idx - 1] = "F"
                    out += 1

        return out
