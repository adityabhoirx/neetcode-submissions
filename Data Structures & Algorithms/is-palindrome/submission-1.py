class Solution:
    def isPalindrome(self, s: str) -> bool:
        string = ""
        for char in s:
            char = char.lower()
            if (char >= "a" and char <= "z") or ('0' <= char <= '9'):
                string = string + char
        revString = string[::-1]
        print(revString)
        print(string)
        return string == revString
