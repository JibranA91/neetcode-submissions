class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        nums = numbers
        L, R = 0, len(nums)-1

        while L < R and (nums[L] + nums[R]) != target:
            if nums[L] + nums[R] > target:
                R -= 1
            else:
                L += 1
        
        return [L+1, R+1]