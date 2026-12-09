'''def uniquePathsWithObstacles(self, obstacleGrid):
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])
        
        # If the start or end cell has an obstacle, no path is possible
        if obstacleGrid[0][0] == 1 or obstacleGrid[m - 1][n - 1] == 1:
            return 0
            
        dp = [[0] * n for _ in range(m)]
        dp[0][0] = 1
        
        # Fill first column (blocked if an obstacle appears anywhere above)
        for row in range(1, m):
            if obstacleGrid[row][0] == 0:
                dp[row][0] = dp[row - 1][0]
                
        # Fill first row (blocked if an obstacle appears anywhere to the left)
        for col in range(1, n):
            if obstacleGrid[0][col] == 0:
                dp[0][col] = dp[0][col - 1]
                
        # Fill the rest of the grid
        for row in range(1, m):
            for col in range(1, n):
                if obstacleGrid[row][col] == 0:
                    dp[row][col] = dp[row - 1][col] + dp[row][col - 1]
                    
        return dp[m - 1][n - 1]
print(uniquePathsWithObstacles([[0,0,0],[0,1,0],[0,0,0]]))'''


def uniquepathWithwall(grid):
    m=len(grid)
    n = len(grid[0])
    
    if grid[0][0]==1:
        return 0
    
    dp = [[[0] * n for _ in range(n)] for _ in range(m)]
    dp[0][0]=1
    for i in range(m):
        for j in range(n):
            if grid[i][j]==1:
                dp[i][j]=0
            else:
                if i>0:
                    dp[i][j]=dp[i][j]+dp[i-1][j]
                if j>0:
                    dp[i][j]=dp[i][j]+dp[i][j-1]
    return dp[m-1][n-1]
grid=[[0,0,0],
      [0,1,0],
      [0,0,0]]
print(uniquepathWithwall(grid))