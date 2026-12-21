class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        count = 0
        total = 0

        for i in range(k):
            total += arr[i]
        if total / k >= threshold:
            count += 1

        L = 0
        for R in range(k, len(arr)):
            total = total + arr[R] - arr[L]
            if total / k >= threshold:
                count += 1
            L += 1

        return count