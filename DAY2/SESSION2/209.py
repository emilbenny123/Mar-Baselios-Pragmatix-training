class Solution(object):
    def minSubArrayLen(self, target, nums):
        left=0
        minlength=0
        for right in range(len(nums)):
            total+=nums[right]
            if total>=target:
                minlength=min(minlength,right-left+1)
            total-=nums[left]
            left+=1
        return minlength    
            
        
            
        