from collections import Counter
class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        l = [0,0]
        count = Counter(nums)
        for i in range(1, len(nums)+1):
            if count[i]==2:
                l[0]=i
            elif i not in nums:
                l[1]=i
        return l