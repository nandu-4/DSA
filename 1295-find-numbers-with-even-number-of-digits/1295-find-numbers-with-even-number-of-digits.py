class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        n=len(nums)
        even=0
        for i in range (n):
            count=len(str(nums[i]))
            if count%2==0 :
                even+=1
        return even
               