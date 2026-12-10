class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        n=len(nums)
        res=[]
        dict={}
        for i in range(n):
            if nums[i] in dict:
                dict[nums[i]]+=1
            else:
                dict[nums[i]]=1
        for key, val in dict.items():
            if val==2:
                res.append(key)
        return res
        

        