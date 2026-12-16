class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        
        maxarea = 0
        while l < r:
            width = r - l
            height = min(heights[l], heights[r])
            area = width * height
            if heights[l] > heights[r]:
                r -= 1
                maxarea = max(area, maxarea)
            elif heights[l] < heights[r]:
                l += 1
                maxarea = max(area, maxarea)
            else:
                l += 1
                maxarea = max(area, maxarea)
        return maxarea