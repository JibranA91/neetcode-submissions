class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        d = {}
        for i,n in enumerate(nums):
            diff = abs(d.get(n,i) - i)

            if 0 < diff <= k:
                return True
            
            d[n] = i
        
        return False