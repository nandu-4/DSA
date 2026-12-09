class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n=len(nums)
        pref=[1]*n
        suff=[1]*n
        prodarr=[]
        pref[0]=1
        for i in range(1,n):
            pref[i]=pref[i-1]*nums[i-1]
        suff[n-1]=1
        for i in range(n-2,-1,-1) :
             suff[i]=suff[i+1]*nums[i+1]
        for i in range(n):
            prodarr.append(pref[i]*suff[i])
        return prodarr

        