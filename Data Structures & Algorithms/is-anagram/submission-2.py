class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ts = [0]*26
        ss = [0]*26
        for i in t:
            ts[ord(i) - ord("a")]+=1
        for j in s:
            ss[ord(j) - ord("a")]+=1
        if ts==ss:
            return True
        return False
