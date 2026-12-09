class Solution(object):
    def search(self, nums, target):
            low=0
            high=len(nums)-1
            ans=-1
            while low<=high:
                mid=low+(high-low)//2
                if nums[mid]==target:
                    return mid
                elif nums[mid]<target:
                    low=mid+1
                elif nums[mid]>target:
                    high=mid-1
                else:
                    return -1  
            return -1
s=Solution()
print(s.search([-1,0,3,5,9,12],12))