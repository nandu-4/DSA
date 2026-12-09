class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n=len(nums)
        pref=[1]*n   # creates a list of elements where every ele is initialised by 1
        suff=[1]*n
        prodarr=[1]*n
        for i in range(1,n):
            pref[i]=pref[i-1]*nums[i-1]
        for i in range(n-2,-1,-1) :
             suff[i]=suff[i+1]*nums[i+1]
        for i in range(n):
            prodarr[i]=pref[i]*suff[i]
        return prodarr

        