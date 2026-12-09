class Solution(object):
    def subsets(self, nums):
        result=[]
        self.ops(0,nums,[],result)
        return result
    def ops(self,index,nums,curr,result):
        #add current set
        result.append(curr.copy())
        for i in range(index,len(nums)):
            #choose
            curr.append(nums[i])
            #explore
            self.ops(i+1,nums,curr,result)
            #unchoose
            curr.pop()
            
        
nums=[1,2,3]
obj=Solution()
ans=obj.subsets(nums)
for i in ans:
    print(i)
