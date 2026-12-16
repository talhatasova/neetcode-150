class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r = 0, len(heights)-1
        max_area = float('-inf')
        while l<r:
            hor = r-l
            ver = min(heights[l], heights[r])
            area = hor * ver
            max_area = max(max_area, area)
            if heights[l] >= heights[r]:
                r -= 1
            else:
                l += 1
        return max_area