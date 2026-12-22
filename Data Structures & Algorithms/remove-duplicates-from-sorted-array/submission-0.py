class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        s = set(sorted(nums))
        nums.clear()
        for i in s:
            nums.append(i)
        return len(s)