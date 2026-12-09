class Solution(object):
    def countDigits(self, num):
        count=0
        orig=num
        while num>0:
            digit=num%10
            if orig%digit==0:
                count+=1
            num=num//10
        return count