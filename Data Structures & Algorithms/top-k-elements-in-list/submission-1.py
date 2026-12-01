class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        countMap = {}
        for i, n in enumerate(nums):
            countMap[n] = 1 + countMap[n] if n in countMap else 1

        output = []
        for i in range(k):
            maxVal, maxKey = float("-inf"), None
            for key, val in countMap.items():
                if val > maxVal:
                    maxVal = val
                    maxKey = key
            output.append(maxKey)
            countMap.pop(maxKey)
        return output