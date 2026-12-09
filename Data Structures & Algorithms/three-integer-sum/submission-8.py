class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        res = []
        nums.sort()

        #placeholder
        for i, n in enumerate(nums):
            if i > 0 and (n == nums[i - 1]):
                continue

            #2Sum
            i, j = i + 1, len(nums) - 1
            while i < j:
                threeSum = n + nums[i] + nums[j]
                if threeSum > 0:
                    j -= 1
                elif threeSum < 0:
                    i += 1
                else:
                    res.append([n, nums[i], nums[j]])
                    i += 1

                    while i < j and nums[i] == nums[i - 1]:
                        i += 1

        return res

        