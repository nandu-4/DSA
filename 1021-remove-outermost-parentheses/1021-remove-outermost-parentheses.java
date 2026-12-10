class Solution {
    public String removeOuterParentheses(String s) {
        Stack<Character>st=new Stack<>();
        int i=0;
        StringBuilder sb=new StringBuilder();
        while(i<s.length()){
           char c=s.charAt(i);
           if(c=='('){
                if(!st.isEmpty()){
                    sb.append(c);
                }
                st.push(c);
           }else{
               st.pop();
               if(!st.isEmpty()){
                    sb.append(c);
               }
           }
           i++;
        }
        return sb.toString();
    }
}