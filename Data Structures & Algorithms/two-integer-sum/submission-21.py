class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        uniqueMap = defaultdict()
        for i in range(len(nums)):
            if nums[i] not in uniqueMap:
                uniqueMap[nums[i]] = i
        
        for i in range(len(nums)):
            compliment = target - nums[i]
            if compliment in uniqueMap:
                j = uniqueMap[compliment]
                if i != j:
                    return [i, j]
                else:
                    for k in range(j+1, len(nums)):
                        if nums[k] == nums[i]:
                            return [i, k]