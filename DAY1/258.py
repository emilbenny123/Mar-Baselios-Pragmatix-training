class Solution(object):
    def addDigits(self, num):
        while num>=10:
            sum=0
            while num>0:
                lastDigit=num%10
                sum+=lastDigit
                num//=10
            num=sum
        return num
s=Solution()
print(s.addDigits(245))