class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        longest = 0
        num_set = set(nums)

        for n in num_set:
            if (n - 1) not in num_set:
                curr_length = 1
                while (n + curr_length) in num_set:
                    curr_length += 1
                longest = max(curr_length, longest)

        return longest
        

