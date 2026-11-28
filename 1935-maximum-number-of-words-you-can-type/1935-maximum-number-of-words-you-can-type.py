class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        b=set(brokenLetters)
        count=0
        for word in text.split():
            for i in b:
                if i in word:
                    break
            else:
                count+=1
        return count




        