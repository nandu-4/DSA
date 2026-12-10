class Solution:
    def missingNumber(self, nums: list[int]) -> int:
       n=len(nums)
       arrsum=sum(nums)
       actsum=(n*(n+1))//2
       return actsum-arrsum