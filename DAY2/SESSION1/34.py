class Solution(object):
    def searchRange(self, nums, target):
        first=-1
        last=-1
        for i in range(len(nums)):
            if nums[i]==target:
                if first==-1:
                    first=i
        low=1
        high=max(nums)
        while low<=high:
            mid=low+(high-low)//2
            for n in nums:
                
                if n[mid]==target:
                 return mid[n]
                elif n[mid]<target:
                 low=mid+1
                else:
                 high=mid-1
s=Solution()
print(s.searchRange([5,7,7,8,8,10],8))