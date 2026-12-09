class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid):
        m, n = len(obstacleGrid), len(obstacleGrid[0])

        def UniquePathsRec(row, col):
            if row == m - 1 and col == n - 1 and obstacleGrid[row][col] != 1:
                return 1

            if row == m or col == n:
                return 0

            if obstacleGrid[row][col] == 1:
                return 0

            right = UniquePathsRec(row, col + 1)
            down = UniquePathsRec(row + 1, col)

            return right + down

        return UniquePathsRec(0, 0)
    
    