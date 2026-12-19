class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        stack = list(s[::-1])

        for word in words:
            for ch in word:
                if not stack:
                    return False
                
                if ch == stack[-1]:
                    stack.pop()
                else:
                    return False
            if not stack:
                return True
    
        return False