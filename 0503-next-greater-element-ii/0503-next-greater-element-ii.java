class Solution {
    public int[] nextGreaterElements(int[] nums) {
        int n=nums.length;
        int arr[]=new int[2*n];
        int m=arr.length;
        for(int i=0;i<arr.length;i++){
            if(i<n){
                arr[i]=nums[i];
            }else{
                arr[i]=nums[i-n];
            }
        }
        int ans[]=new int[n];
        Stack<Integer>st=new Stack<>();

        for(int r=m-1;r>=0;r--){
            if(r<n){
            while(!st.isEmpty() && st.peek()<=arr[r]){
                st.pop();
            }
            if(st.isEmpty()){
                ans[r]=-1;
            }else {
                ans[r]=st.peek();
            }
            st.push(arr[r]);
            }else{
               while(!st.isEmpty() && st.peek()<=arr[r]){
                st.pop();
               }
               st.push(arr[r]);
            }
        }
        return ans;
    }
}



// class Solution {
//     public int[] nextGreaterElements(int[] nums) {
//         int n=nums.length;
//         int ans[]=new int[n];
//         Arrays.fill(ans,-1);
//         for(int i=0;i<n;i++){
//             for(int j=i+1;j<=i+n-1;j++){
//                 int idx=j%n;
//                 if(nums[idx]>nums[i]){
//                     ans[i]=nums[idx];
//                     break;
//                 }
//             }
//         }
//         return ans;
//     }
// }