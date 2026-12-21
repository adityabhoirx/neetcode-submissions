class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        prefixArr = [0] * (len(arr) + 1)
        prefixArr[0] = arr[0]

        for i in range(len(arr)):
            prefixArr[i + 1] = prefixArr[i] + arr[i]

        count = 0
        for i in range(len(prefixArr) - k):
            if (prefixArr[k+i] - prefixArr[i]) / k >= threshold:
                count += 1
        
        return count