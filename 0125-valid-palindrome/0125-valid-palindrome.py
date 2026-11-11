class Solution:
    def isPalindrome(self, s: str) -> bool:
        rs="".join(ch.lower() for ch in s if ch.isalnum())
        return rs==rs[::-1]
        