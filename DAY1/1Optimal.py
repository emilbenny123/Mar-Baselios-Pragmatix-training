class Solution(object):
    def twoSum(self, nums, target):
        seen={}
        n=len(nums)
        for i in range(n):
            diff=target-nums[i]
            if diff in seen:
                return [seen[diff],i]
        
            seen[nums[i]]=i
            
            