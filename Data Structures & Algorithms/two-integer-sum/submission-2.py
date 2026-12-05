class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ind = collections.defaultdict(list)
        for i,n in enumerate(nums):
            ind[n].append(i)

        for i,n in enumerate(nums):
            rem = target-n
            if rem in ind:
                for j in ind[rem]:
                    if j != i:
                        return [i,j]