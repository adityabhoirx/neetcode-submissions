class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        minLength = float('inf')
        for j in range(len(nums)):
            total = 0
            for i in range(j, len(nums)):
                total += nums[i]
                if total >= target:
                    minLength = min(minLength, i - j + 1)
                    break

        return 0 if minLength == float('inf') else minLength
