class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)
        stack = []
        mx, mn = [0] * n, [0] * n
        
        # Find the sum of all the minimum.
        for i in range(n):
            while stack and nums[stack[-1]] > nums[i]:
                stack.pop()
            
            j = stack[-1] if stack else -1 # edge case when stack is empty
            mn[i] = mn[j] + (i-j) * nums[i]
            
            stack.append(i)

        stack.clear()

        # Find the sum of all the maximum.
        for i in range(n):
            while stack and nums[stack[-1]] < nums[i]:
                stack.pop()
            
            j = stack[-1] if stack else -1 # edge case when stack is empty
            mx[i] = mx[j] + (i-j) * nums[i]
            
            stack.append(i)
        
        return sum(mx) - sum(mn)