class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nSet = set(nums)
        res = 0

        for n in nums:
            if (n-1) not in nSet:
                le = 1
                while n+le in nSet:
                    le += 1
                res = max(res, le)
        
        return res
                    
