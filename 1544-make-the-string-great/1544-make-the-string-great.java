class Solution {
    public String makeGood(String s) {
         Stack<Character>st=new Stack<>();
        int i=0;
        while(i<s.length()){
            char c=s.charAt(i);
            if( !st.isEmpty() && Character.toLowerCase(st.peek())==Character.toLowerCase(c) && st.peek()!=c){
                st.pop();
            }else{
                st.push(c);
            }
            i++;
        }
        StringBuilder sb=new StringBuilder();
        while(!st.isEmpty()){
            sb.append(st.pop());
        }
        return sb.reverse().toString();
    }
}