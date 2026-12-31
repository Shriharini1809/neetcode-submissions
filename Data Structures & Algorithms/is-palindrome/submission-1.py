class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        string = ""
        for i in s:
            if i.isalpha():
                string += i
            elif i.isdigit():
                string += i
        return string == string[::-1]