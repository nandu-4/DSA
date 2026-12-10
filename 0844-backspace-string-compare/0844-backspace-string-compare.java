class Solution {
    public boolean backspaceCompare(String s, String t) {
        Stack<Character>st1=new Stack<>();
        Stack<Character>st2=new Stack<>();
        // if(s.length()!=t.length()) return false;
        int i=0;
        while(i<s.length()){
            char c=s.charAt(i);
            if(!st1.isEmpty() && c=='#'){
                st1.pop();
            }else if(c!='#'){
                st1.push(c);
            }
            i++;
        }
        int j=0;
        while(j<t.length()){
            char c=t.charAt(j);
            if(!st2.isEmpty() && c=='#'){
                st2.pop();
            }else if(c!='#'){
                st2.push(c);
            }
            j++;
        }
        return st1.equals(st2);
    }
}