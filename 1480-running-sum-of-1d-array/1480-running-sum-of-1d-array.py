class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        n=len(nums)
        runsum=[]
        runsum.append(nums[0])
        for i in range(1,n):
            runsum.append(runsum[i-1]+nums[i])
        return runsum

    