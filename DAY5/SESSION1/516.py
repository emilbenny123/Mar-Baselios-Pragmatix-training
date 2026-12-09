class Solution(object):
    def longestPalindromeSubseq(self, s):
        rev=s[::-1]
        n=len(s)
        dp=[[0]*(n+1) for _ in range(n+1)]
        #LCS DP
        for i in range(1,n+1):
            for j in range(1,n+1):
                if s[i-1]==rev[j-1]:               #if characters match,increment value by 1 from upper left value
                    dp[i][j]=1+dp[i-1][j-1]        #if they donot match,the max(off-diagonal value of left digit and upper digit)
                else:
                    dp[i][j]=max(
                        #top
                        dp[i-1][j],
                        #left
                        dp[i][j-1]
                    )
        return dp[n][n]
j=Solution()
s='bbab'
print(j.longestPalindromeSubseq(s))
        
        
class Solution(object):
    def longestPalindromeSubseq(self, s):
        n = len(s)
    # Create an n x n table initialized with 0s
        dp = [[0] * n for _ in range(n)]
        for i in range(n):
           dp[i][i] = 1
    # Fill the table bottom-up
        for i in range(n - 1, -1, -1):
            for j in range(i + 1, n):
               if s[i] == s[j]:
                dp[i][j] = 2 + dp[i + 1][j - 1]
               else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])
    # Top-right corner holds the answer for the full string s[0..n-1]
        return dp[0][n - 1]