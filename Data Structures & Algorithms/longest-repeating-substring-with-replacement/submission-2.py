class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hm = {}
        l = 0
        best = 0
        mf = 0

        for r in range(len(s)):
            hm[s[r]] = 1 + hm.get(s[r], 0)
            mf = max(mf, hm[s[r]])
            while (r - l + 1) - mf > k:
                hm[s[l]] -= 1
                l += 1
            best = max(best, r - l + 1)


        return best
                    