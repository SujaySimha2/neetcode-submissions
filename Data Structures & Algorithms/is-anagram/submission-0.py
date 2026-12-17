class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashMap_s = dict.fromkeys(s, 0)
        hashMap_t = dict.fromkeys(t, 0)
        for i in s:
            hashMap_s[i] += 1
        for j in t:
            hashMap_t[j] += 1
        if hashMap_s == hashMap_t:
            return True
        else:
            return False