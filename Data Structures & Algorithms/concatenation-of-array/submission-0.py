class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        self.ans = [0]*2*len(nums)
        for i in range(len(nums)):
            self.ans[i] = nums[i]
            self.ans[i+len(nums)] = nums[i]
        return self.ans