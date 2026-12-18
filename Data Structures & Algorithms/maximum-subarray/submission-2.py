class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        def dfs(l, r):
            if l > r:
                return float("-inf")

            m = (l + r) >> 1
            leftSum = rightSum = currentSum = 0
            for i in range(m - 1, l - 1, -1):
                currentSum = currentSum + nums[i]
                if currentSum > leftSum:
                    leftSum = currentSum

            currentSum = 0
            for i in range(m + 1, r + 1):
                currentSum = currentSum + nums[i]
                if currentSum > rightSum:
                    rightSum = currentSum

            return max(leftSum + rightSum + nums[m], dfs(l, m - 1), dfs(m + 1, r))

        return dfs(0, len(nums) - 1)
