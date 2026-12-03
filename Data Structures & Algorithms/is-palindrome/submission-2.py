class Solution:
    def isPalindrome(self, s: str) -> bool:
        string = ""
        
        for i in range(len(s)):
            char = s[i].lower() 
            if 'a' <= char <= 'z' or '0' <= char <= '9':
                string = string + char
        
        i = 0
        j = len(string) - 1
        while i < j:
            if string[i] == string[j]:
                i = i + 1
                j = j - 1
                continue
            else:
                return False
        
        return True