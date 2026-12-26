class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        uniqueMap = defaultdict()
        for i in range(len(nums)):
            uniqueMap[nums[i]] = i
        
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in uniqueMap and i != uniqueMap[diff]:
                return [i, uniqueMap[diff]]