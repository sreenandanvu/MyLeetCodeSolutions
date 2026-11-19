class Solution:
    def frequencySort(self, s: str) -> str:
        count=defaultdict(int)
        for c in s:
            count[c]+=1
        res=dict(sorted(count.items(),key=lambda item: item[1],reverse=True))
        result = ''.join(k * v for k, v in res.items())
        return result
     