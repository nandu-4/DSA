# class Solution:
#     def removeDuplicates(self, nums: list[int]) -> int:
#         n=len(nums)
#         s=set()
#         j=0
#         for i in range(n):
#             if nums[i] not in s:
#                 s.add(nums[i])
#                 nums[j]=nums[i]
#                 j+=1
#         return j

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n=len(nums)
        s=set(nums)
        arr=sorted(s)
        for i in range(len(arr)):
            nums[i]=arr[i]
        return len(arr)
        

