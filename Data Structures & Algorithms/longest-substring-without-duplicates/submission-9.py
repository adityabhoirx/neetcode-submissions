class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxLength = 0
        uniqueMap = defaultdict()

        L = 0
        for R in range(len(s)):
            if s[R] in uniqueMap:
                L = max(uniqueMap[s[R]] + 1, L)
            uniqueMap[s[R]] = R
            maxLength = max(maxLength, R - L + 1)
        return maxLength