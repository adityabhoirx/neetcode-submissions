class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        mapS = {}
        mapT = {}
        for i in range(len(s)):
            if s[i] in mapS:
                mapS[s[i]] = mapS[s[i]] + 1
            else:
                mapS[s[i]] = 1

        for i in range(len(t)):
            if t[i] in mapT:
                mapT[t[i]] = mapT[t[i]] + 1
            else:
                mapT[t[i]] = 1

        large = s
        if len(t) > len(s):
            large = t

        for n in large:
            if n in mapS and n in mapT and mapS[n] == mapT[n] :
                continue
            else:
                return False
        
        return True