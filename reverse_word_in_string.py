class Solution:
    def reverseWords(self, s):
        n=len(s)
        l=0
        ans=""
        string=""
        while l<n:
            
            if s[l]!=" ":
                string+=s[l]
            elif string:
                ans=string+" "+ans
                string=""
            l+=1
        if string:
            ans=string+" "+ans
        return ans.strip()
        