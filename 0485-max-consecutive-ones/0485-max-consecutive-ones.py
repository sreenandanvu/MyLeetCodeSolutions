class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        c,m=0,0
        for i in range(len(nums)):
            if nums[i]==1:
                c+=1
                m=max(m,c)
            else:
                c=0
        return m