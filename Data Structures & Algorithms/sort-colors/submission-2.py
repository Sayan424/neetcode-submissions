class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        count = [0] * 3 #there are only three values possible
        sorted_arr = []
        for i in nums:
            count[i] += 1
        
        i = 0
        for j in range(3):
            while count[j]:
                count[j] -= 1
                nums[i] = j
                i += 1
