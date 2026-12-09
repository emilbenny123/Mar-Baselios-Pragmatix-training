class Solution(object):
    def checkInclusion(self, s1, s2):
        n1=len(s1)
        n2=len(s2)
        if n1>n2:
            return False
        s1count=[0]*26
        windowcount=[0]*26
        
        for i in range(n1):
            s1count[ord(s1[i])-ord('a')]+=1
            windowcount[ord(s2[i])-ord('a')]+=1
            #first window
        if s1count==windowcount:
            return True
            #slide the window
        for right in range(n1,n2):
            windowcount[ord(s2[right])-ord('a')]+=1
            left=right-n1
            windowcount[ord(s2[left])-ord('a')]-=1
            if s1count==windowcount:
               return True
        
        return False
s=Solution()
print(s.checkInclusion("ab","eidbaooo"))
            