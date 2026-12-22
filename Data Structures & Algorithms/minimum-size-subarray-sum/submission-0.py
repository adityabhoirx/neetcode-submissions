class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        minLength = float('inf')
        total = 0

        L = 0
        for R in range(len(nums)):
            total += nums[R]
            while total >= target:
                minLength = min(minLength, R - L + 1)
                total -= nums[L]
                L += 1

        return 0 if minLength == float('inf') else minLength