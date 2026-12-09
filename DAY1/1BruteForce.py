class Solution(object):
    def twoSum(self, nums, target):
        n=len(nums)
        for i in range(n):
            for j in range(n):
                if nums[i]+nums[j]==target:
                    return[i,j]
                
nums=[2,7,11,15]
target=9