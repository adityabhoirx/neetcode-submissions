class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        total = 0
        cur_max = cur_min = 0
        max_sum = min_sum = nums[0]

        for x in nums:
            total += x
            cur_max = max(x, cur_max + x)
            max_sum = max(max_sum, cur_max)
            cur_min = min(x, cur_min + x)
            min_sum = min(min_sum, cur_min)

        return max_sum if max_sum < 0 else max(max_sum, total - min_sum)