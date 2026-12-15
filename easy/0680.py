"""680. Valid Palindrome II"""


class Solution:
    def validPalindrome(self, s: str) -> bool:
        left: int = 0
        right: int = len(s) - 1

        while left < right:
            if s[left] == s[right]:
                left += 1
                right -= 1
            else:
                return self._is_palindrome(
                    s[left + 1 : right + 1]
                ) or self._is_palindrome(s[left:right])

        return True

    def _is_palindrome(self, sub: str) -> bool:
        return sub == sub[-1::-1]
