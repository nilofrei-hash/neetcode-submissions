class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights) - 1 
        Biggest = -1 
        while left < right:
            Seite = min(heights[left], heights[right])
            Summe = Seite * (right - left)
            if Summe > Biggest:
                Biggest = Summe 
                if heights[left] > heights[right]:
                    right -= 1 
                else:
                    left += 1 
            elif heights[left] > heights[right]:
                right -= 1
            else:
                left += 1 
        return Biggest 
        