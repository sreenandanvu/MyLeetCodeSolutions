class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        c=0
        for ch in words:
            for s in ch:
                if s not in allowed:
                    break
            else:
                c+=1
        return c


    

        