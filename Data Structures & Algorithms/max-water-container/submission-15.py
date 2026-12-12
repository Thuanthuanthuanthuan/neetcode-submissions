class Solution:
    def maxArea(self, heights: List[int]) -> int:

        max_area = 0
        left, right = 0, len(heights) - 1

        for i in range(len(heights)):
            curr_area = (right - left) * min(heights[right], heights[left])
            max_area = max(max_area, curr_area)
            
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1

        return max_area

        