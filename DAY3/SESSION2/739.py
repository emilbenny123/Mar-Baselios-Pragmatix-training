class Solution:
    def dailyTemperatures(self, temperatures):
        res=[0]*len(temperatures)
        stack=[]
        for i in range(len(temperatures)):
            while stack and temperatures[stack[-1]]<temperatures[i]:
                index=stack.pop()
                res[index]=i-index
            stack.append(i)
        return res
s=Solution()
print(s.dailyTemperatures([70,72,73,60,40,76,90])    )       
                