class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        n = len(nums)
        prefixSum = [0] * (n + 1)
        for i in range(n):
            prefixSum[i + 1] = prefixSum[i] + nums[i]
        
        minLength = float('inf')
        # print(prefixSum)
        for i in range(n):
            L, R = i, n
            while L < R:
                M = (L + R) // 2
                # print(i, L, R, M, minLength)
                curSum = prefixSum[M + 1] - prefixSum[i]
                if curSum >= target:
                    minLength = min(minLength, M - i + 1)
                    R = M
                else:
                    L = M + 1
        return minLength if minLength != float('inf') else 0