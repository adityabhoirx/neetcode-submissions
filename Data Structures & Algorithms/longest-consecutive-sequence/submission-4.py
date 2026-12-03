class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        setNums = set()
        for n in nums:
            setNums.add(n)
        
        count = 0
        for n in nums:
            if n + 1 in setNums:
                continue
            else:
                tempCount = 1
                while n - 1 in setNums:
                    tempCount += 1
                    n -= 1
                count = tempCount if tempCount > count else count
        return count
