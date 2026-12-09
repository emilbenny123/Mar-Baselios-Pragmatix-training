class Solution:
    def nextGreatII(self,nums):
        n=len(nums)
        result=[-1]*n
        stack=[]
        
        #traverse array
        for i in range(2*n):
            curr=nums[i%n]
            
            #find next greater
            while stack and nums[stack[-1]]<curr:
               index=stack.pop()
               result[index]=curr 
               
               #pushing only the first pass indexes
            if i<n:
                stack.append(i)
            return result
s=Solution()
print(s.nextGreatII([1,2,1]))
            