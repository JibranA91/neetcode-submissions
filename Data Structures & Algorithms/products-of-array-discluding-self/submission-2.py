class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = [1 for n in nums]
        post = [1 for n in nums]

        for i in range(len(nums)-1):
            pre[i+1] = pre[i]*nums[i]

        for i in range(len(nums)-2,-1,-1):
            post[i] = post[i+1] * nums[i+1]

        return [i*j for i,j in zip(pre,post)]