class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n=len(s)
        if n>len(t):
            return False
        i=j=0
        for c in t:
            prev=i
            if j<n and s[j]==c:
                j+=1
            if prev<n:
                j=max(j,prev+1)
            if i<n and s[i]==c:
                i+=1
        return j==n