class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        sub_arr=[nums[i : j +1] for i in range(len(nums)) for j in range(i, len(nums))]
        sqr = [len(set(i)) ** 2 for i in sub_arr]
        return sum(sqr)
