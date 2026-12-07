"""
4131. Decrypt the Message

https://leetcode.com/problems/decrypt-the-message/

Biweekly Contest 197
"""


class Solution:
    def decryptMessage(self, s: str) -> str:
        out: list[str] = []

        for token in s.split(" "):
            encrypted, key_str = token.split("#")

            key: int = int(key_str) % 26

            decrypted: list[str] = [
                chr(ord("a") + (ord(char) - ord("a") - key) % 26) for char in encrypted
            ]

            out.append("".join(decrypted))

        return " ".join(out)
