class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        m=max(nums)
        x=0
        for i in range(len(nums)):
            if nums[i]==m:
                x=i
            else:
                if nums[i]*2>m:
                    return -1
        return x