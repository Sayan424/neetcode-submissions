from collections import Counter
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        count = Counter(nums)
        sorted_arr = []
        for i in range(min(nums), max(nums)+1):
            freq = count[i]
            if freq:
                sorted_arr.extend([i] * freq)
        return sorted_arr