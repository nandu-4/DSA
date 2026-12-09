class Solution:
    def smallestRangeI(self, nums: list[int], k: int) -> int:
        n=len(nums)
        maxi=max(nums)
        mini=min(nums)
        # max=nums[0]
        # min=nums[0]
        # for i in range(n):
        #     if nums[i]>max:
        #         max=nums[i]
        #     if nums[i]<min:
        #         min=nums[i]
        ans=maxi-mini-2*k
        return max(0,ans)