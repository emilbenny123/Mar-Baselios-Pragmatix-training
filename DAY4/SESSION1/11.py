class Solution:
    def maxArea(self, heights):
        l, r = 0, len(heights) - 1
        res = 0

        while l < r:
            area = min(heights[l], heights[r]) * (r - l)
            res = max(res, area)
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        return res
s=Solution()
print(s.maxArea([1,7,2,6]))

class Solution:
    def maxArea(self, heights):
        l, r = 0, len(heights) - 1
        maxArea=0
        while l<r:
            width=r-l
            height=min(heights[l],heights[r])
            area=width*height
            maxArea=max(maxArea,area)
            if heights[l] <= heights[r]:
              l += 1
            else:
              r -= 1
        return maxArea
s=Solution()
print(s.maxArea([1,7,2,1,7,8,6]))        