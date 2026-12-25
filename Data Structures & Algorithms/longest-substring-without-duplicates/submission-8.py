class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxLength = 0
        L = 0
        uniqueSet = set()
        for R in range(len(s)):
            while s[R] in uniqueSet:
                uniqueSet.remove(s[L])
                L = L + 1
            uniqueSet.add(s[R])
            maxLength = max(maxLength, R - L + 1)
            
        return maxLength