class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        self.sortedArr = sorted(nums)
        i, j = 0, len(nums)-1
        while i < j:
            total = self.sortedArr[i] + self.sortedArr[j]
            if total == target:
                idx1 = nums.index(self.sortedArr[i])
                idx2 = nums.index(self.sortedArr[j], idx1+1 if self.sortedArr[i] == self.sortedArr[j] else 0)
                if idx1 < idx2:
                    return [idx1,idx2]
                else:
                    return [idx2,idx1]
            elif total < target:
                i += 1
            else:
                j -= 1
        return []