class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        freq={}
        for i in range(len(nums)):
            freq[nums[i]]=freq.get(nums[i],0)+1
        nums.sort(key=lambda x: (freq[x],-x))
        return nums

        