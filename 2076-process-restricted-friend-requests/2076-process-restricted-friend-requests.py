class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        dsu = DSU(n)
        output = []

        for a, b in requests:
            pa, pb = dsu.getParent(a), dsu.getParent(b)
            pa, pb = pa if pa < pb else pb, pb if pa < pb else pa
            canBe = True

            for u, v in restrictions:
                pu, pv = dsu.getParent(u), dsu.getParent(v)
                pu, pv = pu if pu < pv else pv, pv if pu < pv else pu

                if pa == pu and pb == pv:
                    canBe = False
                    break

            output.append(canBe)

            if canBe:
                dsu.union(a, b)
        
        return output


class DSU:
    def __init__(self, n):
        self.parents = [i for i in range(n)]
        self.roots = [0] * n
    
    def getParent(self, a):
        if self.parents[a] != a:
            self.parents[a] = self.getParent(self.parents[a])
        
        return self.parents[a]
    
    def union(self, a, b):
        pa, pb = self.getParent(a), self.getParent(b)

        if pa == pb:
            return False
        
        if self.roots[pa] > self.roots[pb]:
            self.parents[pb] = pa
        elif self.roots[pb] > self.roots[pa]:
            self.parents[pa] = pb
        else:
            self.roots[pa] += 1
            self.parents[pb] = pa
        
        return True