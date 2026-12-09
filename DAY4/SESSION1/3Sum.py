# Brute force 
class Solution:
    def threeSum(self, nums):
        res=[]
        nums.sort()
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                for k in range(j+1,len(nums)):
                    if nums[i]+nums[j]+nums[k]==0:
                        res.append([nums[i],nums[j],nums[k]])  # duplicates are printed
        return res
                        
s=Solution()
print(s.threeSum([-1,0,1,2,-1,-4]))                     

class Solution:
    def threeSum(self, nums):
        res=set()
        #nums.sort()
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                for k in range(j+1,len(nums)):
                    if nums[i]+nums[j]+nums[k]==0:
                        threesum=tuple(sorted([nums[i],nums[j],nums[k]]))
                        res.add(threesum)
        return [list(t) for t in res]
s=Solution()
print(s.threeSum([-1,0,1,2,-1,-4]))  

# Two pointers-optimal
class Solution:
    def threeSum(self, nums):
        n=len(nums)
        nums.sort()
        res=[]
        for i in range(n-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            l=i+1
            r=n-1
            while l<r:
                totalsum=nums[i]+nums[l]+nums[r]
                if totalsum==0:
                    res.append([
                    nums[i],
                    nums[l],
                    nums[r]
                    ])
                    l+=1
                    r-=1
                    while l<r and nums[l]==nums[l-1]:
                       l=l+1
                    while l<r and nums[r]==nums[r+1]:
                       r=r-1
                elif totalsum<0:
                    l+=1
                else:
                    r-=1
        return res
s=Solution()
print(s.threeSum([-1,0,1,2,-1,-4]))                      