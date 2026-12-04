class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []  #pair: (index, height)
        area = 0
        for index, height in enumerate(heights):
            start = index

            while stack and stack[-1][1] > height:
                i, old_height = stack.pop()
                area = max(area, (index - i) * old_height)
                start = i
            stack.append((start, height))
        width = len(heights)
        for i, height in stack:
            area = max(area, (width - i) * height)
        return area
            


        