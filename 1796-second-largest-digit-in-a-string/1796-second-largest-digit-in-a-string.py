class Solution:
    def secondHighest(self, s: str) -> int:
        arr=list(s)
        n=len(arr)
        max=-1
        smax=-1
        for i in range(n):
            if arr[i].isdigit():
                num=int(arr[i])
                if num>max :
                  smax=max
                  max=num 
                elif num<max and num>smax :
                  smax=num
        return smax