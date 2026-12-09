class Solution:
    def minEatingSpeed(self,bunches,h):
        low=1
        high=max(bunches)
        while low<high:
            mid=low+(high-low)//2
            hours=0
            for bunch in bunches:
                hours+=(bunch+mid-1)//mid
            if hours<=h:
                high=mid
            else:
                low=mid+1
        return low
s=Solution()
bunches=[3,6,7,11]
h=8
print(s.minEatingSpeed(bunches,h))

