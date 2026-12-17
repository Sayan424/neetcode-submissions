class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        if target == nums:
            return nums.index(target)
        elif target != nums:
            nums.append(target)
            nums.sort()
            return nums.index(target)