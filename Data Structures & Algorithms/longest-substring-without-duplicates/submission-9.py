class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        cSet = set()
        L = 0
        for R,c in enumerate(s):
            
            if c not in cSet:
                cSet.add(c)
                longest = max(longest, len(cSet))
            else:
                while s[L] != c:
                    cSet.remove(s[L])
                    L += 1
                L += 1
        
        return longest
            
