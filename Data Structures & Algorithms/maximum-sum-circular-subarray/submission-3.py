class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        n = len(nums)
        maxSum = nums[0]
        for i in range(n):
            curSum = 0
            for offset in range(n):
                curSum = curSum + nums[(i + offset) % n]
                maxSum = max(maxSum,curSum)
        return maxSum
                