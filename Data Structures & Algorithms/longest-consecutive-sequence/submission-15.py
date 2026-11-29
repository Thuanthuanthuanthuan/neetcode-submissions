class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        
        # remove dup, find smallest value of sequence, increment to limit
        # update  longest variable, return variable

        num_set = set(nums)
        longest = 0

        for num in num_set:
            if (num - 1) not in num_set:
                length = 1
                while (num + length) in num_set:
                    length += 1

                longest = max(longest, length)

        return longest


        