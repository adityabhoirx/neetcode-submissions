class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        self.sortedArr = sorted(nums)
        i, j = 0, len(nums)-1
        while i < j:
            total = self.sortedArr[i] + self.sortedArr[j]
            if total == target:
                if self.sortedArr[i] == self.sortedArr[j]:
                    return [nums.index(self.sortedArr[i]), nums.index(self.sortedArr[i],i+1)]
                return [nums.index(self.sortedArr[i]), nums.index(self.sortedArr[j])]
            elif total < target:
                i += 1
            else:
                j -= 1
        return []