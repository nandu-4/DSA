class Solution:
    def smallestRangeI(self, nums: list[int], k: int) -> int:
        n=len(nums)
        # maxi=max(nums)
        # mini=min(nums)
        maxi=nums[0]
        mini=nums[0]
        for i in range(n):
            if nums[i]>maxi:
                maxi=nums[i]
            if nums[i]<mini:
                mini=nums[i]
        ans=maxi-mini-2*k
        return max(0,ans)