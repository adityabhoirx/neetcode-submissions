class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        A = []

        for i in range(len(nums)):
            A.append([nums[i], i])

        A.sort()

        i = 0
        j = len(nums) - 1
        while i < j:
            total = A[i][0] + A[j][0]
            if total == target:
                return [min(A[i][1], A[j][1]), max(A[i][1], A[j][1])]
            elif total < target:
                i += 1
            else:
                j -= 1

        return []
