class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # initialize list size of nums
        ans = [1] * len(nums)

        #prefix
        prefix = 1
        for i in range(len(nums)):
            ans[i] = prefix
            prefix *= nums[i]


        #suffix
        suffix = 1
        for i in range(len(nums) - 1, -1, -1):
            ans[i] *= suffix
            suffix *= nums[i]

        return ans
        