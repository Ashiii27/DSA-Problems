from collections import deque

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)
        queue = deque([(0, 0, 0)])
        visited = {(0, 0, 0)}

        def push(i: int, j: int, diff: int) -> None:
            if (i, j, diff) not in visited:
                visited.add((i, j, diff))
                queue.append((i, j, diff))

        while queue:
            i, j, diff = queue.popleft()
            if i == n and j == m and diff == 0:
                return True
            
            # Expand up to 3 consecutive digits in s1
            if i < n and s1[i].isdigit():
                val = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    val = val * 10 + int(s1[k])
                    push(k + 1, j, diff + val)

            # Expand up to 3 consecutive digits in s2
            elif j < m and s2[j].isdigit():
                val = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break
                    val = val * 10 + int(s2[k])
                    push(i, k + 1, diff - val)

            # Consume or match letters when neither pointer is on a digit
            else:
                if diff > 0 and j < m:
                    push(i, j + 1, diff - 1)
                elif diff < 0 and i < n:
                    push(i + 1, j, diff + 1)
                elif diff == 0 and i < n and j < m and s1[i] == s2[j]:
                    push(i + 1, j + 1, 0)

        return False