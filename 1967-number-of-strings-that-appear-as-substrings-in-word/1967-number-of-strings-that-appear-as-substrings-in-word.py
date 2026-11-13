class Solution:
    def numOfStrings(self, patterns: list[str], word: str) -> int:
        c=0
        for ch in patterns:
            if ch in word:
                c+=1
        return c
        