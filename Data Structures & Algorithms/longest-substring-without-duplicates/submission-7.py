class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L=0
        window = set()
        res = 0
        for R,c in enumerate(s):
            if c not in window:
                window.add(c)
                res = max(res, len(window))
            else:
                while s[L] != c:
                    window.remove(s[L])
                    L += 1
                L += 1
        
        return res
