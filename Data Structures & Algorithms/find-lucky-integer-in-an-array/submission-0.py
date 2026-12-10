from collections import Counter
class Solution:
    def findLucky(self, arr: List[int]) -> int:
        count = Counter(arr)
        l =[key for key, val in count.items() if key == val]
        
        return max(l) if l else -1   