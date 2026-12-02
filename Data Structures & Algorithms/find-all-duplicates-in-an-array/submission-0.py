from collections import Counter
class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        nums = Counter(nums)
        res = []

        for i, j in nums.items():
            if j == 2:
                res.append(i)
        return res
