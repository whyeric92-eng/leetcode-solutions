class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        INF = float('inf')
        dp = [INF] * (amount + 1)
        if amount == 0:
            return 0
        for c in coins:
            if c <= amount:
                dp[c] = 1
        for i in range (1, amount + 1):
            for c in coins:
                if i > c:
                    dp[i] = min(dp[i], dp[i-c] + 1)
        return dp[amount] if dp[amount] != INF else -1