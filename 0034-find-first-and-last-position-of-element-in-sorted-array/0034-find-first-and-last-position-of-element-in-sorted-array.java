class Solution {
    public int[] searchRange(int[] nums, int target) {
        int first=first(nums,target);
        int last=last(nums,target);
        return new int[]{first,last};
    }
    public static int first(int nums[],int target){
        int n=nums.length;
        int first=-1;
        int left=0;
        int right=n-1;
        while(left<=right){
            int mid=(left+right)/2;
            if(nums[mid]==target){
                first=mid;
                right=mid-1;
            }else if(nums[mid]<target){
                left=mid+1;
            }
            else{
                right=mid-1;
            }
        }
        return first;
    }
    public static int last(int nums[],int target){
        int n=nums.length;
        int last=-1;
        int left=0;
        int right=n-1;
        while(left<=right){
            int mid=(left+right)/2;
            if(nums[mid]==target){
                last=mid;
                left=mid+1;
            }
            else if(nums[mid]<target){
                left=mid+1;
            }else{
                right=mid-1;
            }
        }
        return last;
    }
}