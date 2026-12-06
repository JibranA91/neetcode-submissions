class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = collections.defaultdict(int)
        maxf = 0
        L=0
        res = 0
        for R in range(len(s)):
            counts[s[R]] += 1            
            maxf = max(maxf, counts[s[R]])

            while ((R-L) + 1) - maxf > k:
                counts[s[L]] -= 1
                maxf = max(maxf, counts[s[L]])
                L += 1
            res = max(res, (R-L) + 1)
        

        return res
