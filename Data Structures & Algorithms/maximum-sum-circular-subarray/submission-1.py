class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        n = len(nums)
        maxSum = float('-inf')
        for i in range(n):
            curSum = 0
            for offset in range(n):
                index = (i + offset) % n
                curSum = curSum + nums[index]
                maxSum = max(maxSum,curSum)
                curSum = max(curSum, 0)
        return maxSum
                