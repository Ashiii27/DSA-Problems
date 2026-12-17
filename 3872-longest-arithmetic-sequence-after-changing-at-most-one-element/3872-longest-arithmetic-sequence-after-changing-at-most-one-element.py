class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        pref = [2] * n; pref[0] = 1
        suff = [2] * n; suff[-1] = 1
        for i in range(2, n):
            if nums[i]-nums[i-1]==nums[i-1]-nums[i-2]:
                pref[i] = pref[i-1]+1
        
        for i in range(n-3, -1, -1):
            if nums[i+1]-nums[i]==nums[i+2]-nums[i+1]:
                suff[i] = suff[i+1]+1
        
        res = 2
        for i in range(n):
            if i>0:
                res = max(res, pref[i-1]+1)
            if i<n-1:
                res = max(res, suff[i+1]+1)
            if 0<i<n-1 and (nums[i+1]-nums[i-1]) % 2 == 0:
                d = (nums[i+1]-nums[i-1])//2
                L = pref[i-1] if i>=2 and nums[i-1]-nums[i-2]==d else 1
                R = suff[i+1] if i<=n-3 and nums[i+2]-nums[i+1]==d else 1
                res = max(res, L+1+R)
        return res