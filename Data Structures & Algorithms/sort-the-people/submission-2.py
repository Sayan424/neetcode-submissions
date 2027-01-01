class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        paired = sorted(zip(heights, names), reverse=True)
        return [n for _,n in paired]