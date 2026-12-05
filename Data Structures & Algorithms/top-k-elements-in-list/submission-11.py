class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        
        buckets = [[] for i in range(n)]
        counts = collections.Counter(nums)

        for n,c in counts.items():
            buckets[c-1].append(n)
        
        res = []
        for b in buckets[::-1]:
            res += b
            if len(res) > k:
                break

        return res[:k]