class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:

        count = 0
        tempCount = 0
        for i in range(len(nums)):
            print(i,tempCount)
            if nums[i] == 1:
                tempCount = tempCount + 1
                if tempCount > count:
                    count = tempCount
            else:
                tempCount = 0
        return count