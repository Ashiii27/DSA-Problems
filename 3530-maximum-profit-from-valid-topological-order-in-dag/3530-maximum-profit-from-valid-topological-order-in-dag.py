class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:
            ans = 0
            score.sort()
            for i, s in enumerate(score):
                ans += (i + 1) * s
            return ans
        graph = defaultdict(list)
        indegree = [0 for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            indegree[v] += 1
        dp = {}

        def solve(mask):
            order = mask.bit_count()
            if order == n:
                return 0
            if mask in dp:
                return dp[mask]
            ans = float("-inf")
            for i in range(n):
                if not (mask & (1 << i)) and indegree[i] == 0:
                    for node in graph[i]:
                        indegree[node] -= 1
                    ans = max(
                        ans,
                        (order + 1) * score[i] + solve(mask | (1 << i))
                    )
                    for node in graph[i]:
                        indegree[node] += 1
            dp[mask] = ans
            return ans

        return solve(0)