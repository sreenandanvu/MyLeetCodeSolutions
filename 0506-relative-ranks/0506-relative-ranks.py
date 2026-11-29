class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        sorted_score=sorted(score, reverse=True)
        hashmap={}
        for i,val in enumerate(sorted_score):
            if i==0:
                hashmap[val]="Gold Medal"
            elif i==1:
                hashmap[val]="Silver Medal"
            elif i==2:
                hashmap[val]="Bronze Medal"
            else:
                hashmap[val]=str(i+1)
        res=[hashmap[val] for val in score]
        return res
