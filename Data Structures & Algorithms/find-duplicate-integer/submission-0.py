from collections import Counter
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        count = Counter(nums)
        for key, values in count.items():
            if values >= 2:
                return key