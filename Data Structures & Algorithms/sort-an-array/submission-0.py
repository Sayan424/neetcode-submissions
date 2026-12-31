from collections import Counter
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        count = Counter(nums)
        sorted_arr = []
        for i in range(min(nums), max(nums)+1):
            if i in nums:
                for j in range(count[i]):
                    sorted_arr.append(i)
        return sorted_arr