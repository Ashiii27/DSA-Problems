class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        def dfs(a):
            used.add(a)
            vertex[a] = len(components) - 1
            components[-1].append(s[a])
            for b in swap[a]:
                if b not in used:
                    dfs(b)
        n = len(s)
        swap = defaultdict(list)
        for a, b in pairs:
            swap[a].append(b)
            swap[b].append(a)
        vertex = [-1] * n
        components = []
        used = set()
        for i in swap:
            if i not in used:
                components.append([])
                dfs(i)
        for comp in components:
            comp.sort(reverse=True)
        ans = list(s)
        for i in range(n):
            if vertex[i] >= 0:
                ans[i] = components[vertex[i]].pop()
        return "".join(ans)