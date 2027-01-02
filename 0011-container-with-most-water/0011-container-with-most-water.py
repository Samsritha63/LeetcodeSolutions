class Solution:
    def maxArea(self, height: list[int]) -> int:
        left, right = 0, len(height)-1
        maxArea = 0
        while (left<right):
            currArea = (abs(right - left))* min(height[left],height[right])
            maxArea = max(maxArea, currArea)
            if height[left] < height[right]:
                left+=1
            else:
                right-=1
        return maxArea