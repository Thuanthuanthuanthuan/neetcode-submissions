class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        longest = 0
        num_set = set()
        l = 0

        for r in range(len(s)):
            while s[r] in num_set:
                num_set.remove(s[l])
                l += 1

            num_set.add(s[r])
            longest = max(longest, r - l + 1)

        return longest



            


        