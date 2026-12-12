class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)

        bestTwoProd = max(abs(nums[n - 1] * nums[n - 2]), abs(nums[0] * nums[1]), abs(nums[0] * nums[n - 1]))

        return bestTwoProd * 100000

        