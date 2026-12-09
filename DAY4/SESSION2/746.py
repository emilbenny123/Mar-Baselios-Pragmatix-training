def mincost(costs):
    n=len(costs)
    dp = [0] * (n+1)
    dp[0] = 0
    dp[1] = 0
    for i in range(2, n+1):
        onestep=dp[i-1]+costs[i-1]
        twostep=dp[i-2]+costs[i-2]
        dp[i]=min(onestep,twostep)
    return dp[n]
costs=[10,15,20]
print(mincost(costs))
    