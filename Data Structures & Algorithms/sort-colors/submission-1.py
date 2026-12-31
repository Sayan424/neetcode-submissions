from collections import Counter
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        count = Counter(nums)
        sorted_arr = []
        for i in range(min(nums), max(nums)+1):
            freq = count[i]
            if freq:
                sorted_arr.extend([i] * freq)
        nums[:] = sorted_arr   

