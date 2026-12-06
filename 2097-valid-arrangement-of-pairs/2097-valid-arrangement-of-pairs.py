from collections import defaultdict

class Solution:
    def validArrangement(self, pairs):
        graph = defaultdict(list)
        indeg = defaultdict(int)
        outdeg = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            outdeg[u] += 1
            indeg[v] += 1

        start = pairs[0][0]
        for node in outdeg:
            if outdeg[node] - indeg[node] == 1:
                start = node
                break

        stack = [start]
        path = []

        while stack:
            u = stack[-1]

            if graph[u]:
                stack.append(graph[u].pop())
            else:
                path.append(stack.pop())

        path.reverse()

        ans = []
        for i in range(len(path) - 1):
            ans.append([path[i], path[i + 1]])

        return ans