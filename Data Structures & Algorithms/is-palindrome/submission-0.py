class Solution:
    def isPalindrome(self, s: str) -> bool:
        to_remove = {" ", "!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "+", "_", "=", "[", "]", "{", "}", "'", "\"", "\\", "|", ";", ":", ",", ".", "<", ">", "/", "?", "~", "`"}
        s = "".join(c for c in s if c not in to_remove)
        s = s.lower()
        for i in range(int(len(s)//2)):
            if s[i] != s[len(s)-i-1]:
                return False
        return True