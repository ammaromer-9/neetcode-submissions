class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ss = [0]* 26
        ts = [0]* 26

        for i in s:
            ss[ord(i) - ord("a")] += 1
        for j in t:
            ts[ord(j) - ord("a")] += 1
        if ss == ts:
            return True
        else:
            return False


        