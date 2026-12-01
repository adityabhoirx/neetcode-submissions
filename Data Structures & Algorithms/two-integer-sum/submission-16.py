class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        self.myMap = {}
        for i,n in enumerate(nums):
            self.myMap[n] = i

        for i,n in enumerate(nums):
            diff = target - n
            if diff in self.myMap and self.myMap[diff] != i:
                return [i , self.myMap[diff]]
        return []
