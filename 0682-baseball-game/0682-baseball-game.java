class Solution {
    public int calPoints(String[] operations) {
        Stack<Integer>st=new Stack<>();
        int i=0;
        while(i<operations.length){
            if(operations[i].equals("C") && !st.isEmpty()){
                    st.pop();
            }else if(operations[i].equals("D") && !st.isEmpty()){
                int n1=st.peek();
                st.push(n1*2);
            }else if(operations[i].equals("+") && st.size()>=2){
                int num1=st.get(st.size()-1);
                int num2=st.get(st.size()-2);
                st.push(num1+num2);
            }else{
                int num=Integer.parseInt(operations[i]);
                st.push(num);
            }
            i++;
        }
        int sum=0;
        while(!st.isEmpty()){
            sum+=st.pop();
        }
        return sum;
    }
}