class Solution:
    def check(self, nums: list[int]) -> bool:
        n=len(nums)
        res=sorted(nums)
        for i in range(n):
            first=res[0]
            for j in range(n-1):
                res[j]=res[j+1]
            res[n-1]=first
            if res==nums:
                return True
        return  False