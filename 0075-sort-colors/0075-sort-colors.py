class Solution:
    def sortColors(self, nums: list[int]) -> None:
        n=len(nums)
        maxx=max(nums)
        counts=[0]*(maxx+1)
        for k in nums:
            counts[k]+=1
        i=0
        for x in range(maxx+1):
            while counts[x]>0:
                nums[i]=x
                i+=1
                counts[x]-=1


        