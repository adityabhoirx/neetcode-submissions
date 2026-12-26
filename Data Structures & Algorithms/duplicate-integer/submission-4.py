class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        uniqueSet = set()
        for n in nums:
            uniqueSet.add(n)
        
        return len(uniqueSet) != len(nums)