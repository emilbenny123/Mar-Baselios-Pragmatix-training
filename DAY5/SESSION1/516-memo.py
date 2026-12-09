def longestPalindromeSubseq(s):
    rev = s[::-1]
    n = len(s)
    # Use -1 to mark uncomputed states
    memo = [[-1] * (n + 1) for _ in range(n + 1)]

    def lcs(i: int, j: int) -> int:
        # Base case: reached the start of either string
        if i == 0 or j == 0:
            return 0
        
        # Return cached result if already computed
        if memo[i][j] != -1:
            return memo[i][j]
        
        if s[i - 1] == rev[j - 1]:
            memo[i][j] = 1 + lcs(i - 1, j - 1)
        else:
            memo[i][j] = max(
                lcs(i - 1, j),  # skip character in s
                lcs(i, j - 1)   # skip character in rev
            )
            
        return memo[i][j]

    return lcs(n, n)
