class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for i in range(len(nums))]

        counts = collections.Counter(nums)

        for n,c in counts.items():
            buckets[c-1].append(n)
        
        result = []
        for r in buckets[::-1]:
            result += r
            if len(result) >= k:
                break
        
        return result[:k]