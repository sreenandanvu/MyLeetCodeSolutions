class Solution:
    def findGCD(self, nums: list[int]) -> int:
        a=abs(max(nums))
        b=abs(min(nums))
        while b:
            a,b=b,a%b
        return a
