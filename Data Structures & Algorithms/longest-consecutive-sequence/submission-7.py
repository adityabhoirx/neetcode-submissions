class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set()

        for n in nums:
            numSet.add(n)

        count = 0

        for n in nums:
            tempCount = 1
            if n - 1 not in numSet and n + 1 in numSet:
                m = n
                while m + 1 in numSet:
                    tempCount = tempCount + 1
                    m = m + 1
            count = tempCount if tempCount > count else count
        
        return count
                