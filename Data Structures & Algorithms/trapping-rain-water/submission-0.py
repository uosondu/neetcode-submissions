class Solution:
    def trap(self, height: List[int]) -> int:
        maxL, maxR = height[0], height[-1]
        left, right, = 0, len(height) - 1
        res = 0

        while left <= right:

            if maxL <= maxR:
                res += max(0, maxL - height[left])
                maxL = max(maxL, height[left])
                left += 1

            else:
                res += max(0, maxR - height[right])
                maxR = max(maxR, height[right])
                right -= 1

        return res





