class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # First row has only 1 way to reach each cell (moving strictly right)
        dp = [1] * n
        
        for _ in range(1, m):
            for j in range(1, n):
                # dp[j] is the cell above; dp[j - 1] is the cell to the left
                dp[j] += dp[j - 1]
                
        return dp[-1]
