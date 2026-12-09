# class Solution:
#     def runningSum(self, nums: list[int]) -> list[int]:
#         n=len(nums)
#         runsum=[]
#         runsum.append(nums[0])
#         for i in range(1,n):
#             runsum.append(runsum[i-1]+nums[i])
#         return runsum

class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        n=len(nums)
        runsum=[0]*n
        runsum[0]=nums[0]
        for i in range(1,n):
            runsum[i]=runsum[i-1]+nums[i]
        return runsum

    