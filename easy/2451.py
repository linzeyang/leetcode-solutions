"""2451. Odd String Difference"""


class Solution:
    def oddString(self, words: list[str]) -> str:
        dic: dict[tuple[int, ...], list[str]] = {}

        for word in words:
            diff = self.get_diff(word)

            if diff not in dic:
                if dic and len(next(iter(dic.values()))) > 1:
                    return word
                dic[diff] = [word]
            else:
                if len(dic) == 1:
                    dic[diff].append(word)
                else:
                    for k, v in dic.items():
                        if k != diff:
                            return v[0]

        return ""

    def get_diff(self, word: str) -> tuple[int, ...]:
        return tuple((ord(word[i]) - ord(word[i - 1])) for i in range(1, len(word)))
