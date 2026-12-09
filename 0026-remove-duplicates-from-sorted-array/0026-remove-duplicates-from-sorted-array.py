class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n=len(nums)
        s=set()
        j=0
        for i in range(n):
            if nums[i] not in s:
                s.add(nums[i])
                nums[j]=nums[i]
                j+=1
        return j

