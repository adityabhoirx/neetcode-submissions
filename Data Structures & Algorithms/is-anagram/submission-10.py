class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countMap = defaultdict()
        for char in s:
            if char in countMap:
                countMap[char] = countMap[char] + 1
            else:
                countMap[char] = 1

        for char in t:
            if char in countMap:
                countMap[char] = countMap[char] - 1
            else:
                return False
        
        for count in countMap.values():
            if count != 0:
                return False

        return True