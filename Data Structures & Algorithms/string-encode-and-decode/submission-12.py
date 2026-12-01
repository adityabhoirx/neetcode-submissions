class Solution:

    def encode(self, strs: List[str]) -> str:
        idx = ""
        encoded = ""
        for i in range(len(strs)):
            idx = idx + "z" + str(len(strs[i]))
            encoded = encoded + strs[i]
        return str(len(strs)) + "z" + encoded + idx

    def decode(self, s: str) -> List[str]:
        decoded = []
        idx = []
        totalIndexes = ""

        i = 0
        while s[i] != 'z':
            totalIndexes = totalIndexes + s[i]
            i = i + 1
        totalIndexes = int(totalIndexes)
        point = i + 1

        i = len(s)-1
        temp = ""
        while len(idx) < totalIndexes:
            if s[i] == "z":
                idx.append(int(temp))
                temp = ""
            else:
                temp = s[i] + temp
            i = i - 1
        
        idx.reverse()

        for i in range(len(idx)):
            prevPoint = point
            point = point+idx[i]
            decoded.append(s[prevPoint:point])

        return decoded