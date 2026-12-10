from collections import Counter
class Solution:
    def findLucky(self, arr: List[int]) -> int:
        count = Counter(arr)
        ans = -1
        for key, val in count.items():
            if key == val and key > ans:
                ans = key
        return ans   