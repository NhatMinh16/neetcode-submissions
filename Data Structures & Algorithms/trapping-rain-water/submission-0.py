class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        maxL, maxR = height[left], height[right]
        amount = 0
        while left < right:
            if maxR >= maxL:
                left += 1
                if maxL > height[left]:
                    amount += maxL - height[left]
                else:
                    maxL = height[left]
            else:
                right -= 1
                if maxR > height[right]:
                    amount += maxR - height[right]
                else:
                    maxR = height[right]
        return amount
