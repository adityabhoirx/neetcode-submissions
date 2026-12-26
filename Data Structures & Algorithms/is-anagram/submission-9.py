class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        while s:
            char = s[0]
            s = s.replace(char, "", 1)
            if char in t:
                t = t.replace(char, "", 1)
            else:
                return False
        return s == t