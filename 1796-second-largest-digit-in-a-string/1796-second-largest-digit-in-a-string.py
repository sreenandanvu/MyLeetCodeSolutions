class Solution:
    def secondHighest(self, s: str) -> int:
        r=[]
        for x in s:
            if x.isdigit():
                r.append(int(x))
        u=list(set(r))
        u.sort()
        print(u)
        if len(u)>1:
            return u[len(u)-2]
        else:
            return -1


        