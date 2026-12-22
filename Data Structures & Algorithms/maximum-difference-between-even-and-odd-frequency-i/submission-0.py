from collections import Counter 
class Solution:
    def maxDifference(self, s: str) -> int:
        count = Counter(s).values()
        max_odd = max(i for i in count  if i % 2 == 1)
        max_even = max(i for i in count if i % 2 == 0)
        return max_odd - max_even