n = [[1,0,0,0],
      [1,1,0,1],
      [0,1,0,0],
      [1,1,1,1]]
a = [list(map(int, input().split())) for _ in range(n)]
vis = [[0]*n for _ in range(n)]

def dfs(i, j, path):
    if i == n-1 and j == n-1:
        print(path)
        return True

    vis[i][j] = 1

    for x, y, d in [(1,0,'D'), (0,1,'R'), (-1,0,'T'), (0,-1,'L')]:
        r, c = i+x, j+y

        if 0 <= r < n and 0 <= c < n and a[r][c] == 1 and vis[r][c] == 0:
            if dfs(r, c, path+d):
                return True

    vis[i][j] = 0
    return False

if a[0][0] == 1 and not dfs(0, 0, ""):
    print("No path")