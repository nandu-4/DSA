class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        nums=sorted(nums)
        n=len(nums)
        list=[]
        for i in range(n):
            if nums[i]==target:
                list.append(i)
        return list
                