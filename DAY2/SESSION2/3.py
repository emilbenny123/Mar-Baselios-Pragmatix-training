
class Solution:
    def longestsubstring(self,s):
        left=0
        maxlength=0
        hashSet=set()
        for right in range(len(s)):
            while s[right] in hashSet:
                hashSet.remove(s[left])
                left+=1
            hashSet.add(s[right])
            maxlength=max(maxlength,right-left+1)
        return maxlength
           
s="abcaacbb"
f=Solution()
print(f.longestsubstring(s))