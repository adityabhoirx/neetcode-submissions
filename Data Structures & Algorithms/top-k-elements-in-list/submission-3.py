class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        countMap = {}
        arr = [[] for n in range(len(nums))]
        for num in nums:
            countMap[num] = 1 + countMap.get(num, 0)
            
        for key, val in countMap.items():
            arr[val-1].append(key)

        res = []
        for i in range(len(nums) - 1, -1, -1):
            if arr[i] and len(res) < k:
                for elem in arr[i]:
                    res.append(elem)
        return res
