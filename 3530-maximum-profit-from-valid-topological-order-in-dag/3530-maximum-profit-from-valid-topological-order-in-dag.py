class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:

        pre = [0] * n

        # Build prerequisite masks
        for u, v in edges:
            pre[v] |= (1 << u)

        size = 1 << n

        # DP initialization
        dp = [-1] * size
        dp[0] = 0

        # Iterate through all subsets
        for mask in range(size):

            if dp[mask] == -1:
                continue

            # Next position
            pos = mask.bit_count() + 1

            for i in range(n):

                # Skip already processed nodes
                if mask & (1 << i):
                    continue

                # Check whether all prerequisites are processed
                if (mask & pre[i]) == pre[i]:

                    new_mask = mask | (1 << i)

                    profit = dp[mask] + score[i] * pos

                    dp[new_mask] = max(
                        dp[new_mask],
                        profit
                    )

        return dp[size - 1]
