class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left=0
        right=len(heights)-1
        dist=0
        result=0
        while left<right:
                dist=right-left
                area=min(heights[left],heights[right])*dist
                if heights[left]<heights[right]:
                    left+=1
                else:
                    right-=1
                if result<area:
                    result=area
        return result



